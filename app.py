
import streamlit as st

from predict import predict_career
from roadmap import get_roadmap
from skill_analysis import analyze_skill_gap


# Page settings
st.set_page_config(
    page_title="AI Career Guidance System",
    page_icon="🎓",
    layout="centered"
)

# Main heading
st.title("🎓 AI-Based Career Guidance System")

st.write(
    "Discover your suitable career based on your skills "
    "and interests."
)

st.divider()

# Student details
st.header("👩‍🎓 Student Information")

name = st.text_input("Enter your name")
education = st.selectbox(
    "Select your education",
    ["School Student", "Diploma", "Undergraduate", "Postgraduate"]
)

department = st.text_input("Enter your department")

st.divider()

# Skills
st.header("💻 Rate Your Skills")

python_skill = st.slider("Python", 0, 100, 50)
java_skill = st.slider("Java", 0, 100, 50)
sql_skill = st.slider("SQL", 0, 100, 50)
maths_skill = st.slider("Mathematics", 0, 100, 50)
problem_skill = st.slider("Problem Solving", 0, 100, 50)

st.divider()

# Interests
st.header("❤️ Your Interests")

interests = st.multiselect(
    "Choose your interests",
    [
        "Artificial Intelligence",
        "Software Development",
        "Data Science",
        "Cybersecurity",
        "Cloud Computing"
    ]
)

st.divider()

# Career prediction
if st.button("🚀 Find My Career", use_container_width=True):

    if not name.strip():
        st.warning("Please enter your name.")

    else:
        try:
            # Predict career
            predicted_career = predict_career(
                python_skill,
                java_skill,
                sql_skill,
                maths_skill,
                problem_skill
            )

            st.success(
                f"Hello {name}! Your recommended career is:"
            )

            st.subheader(f"🎯 {predicted_career}")

            # Skill gap analysis
            st.header("📊 Skill Gap Analysis")

            student_skills = {
                "Python": python_skill,
                "Java": java_skill,
                "SQL": sql_skill,
                "Maths": maths_skill,
                "Problem Solving": problem_skill
            }

            missing_skills = analyze_skill_gap(
                predicted_career,
                student_skills
            )

            if missing_skills:
                st.warning("Skills you need to improve:")

                for skill in missing_skills:
                    st.write(f"• {skill}")

            else:
                st.success(
                    "Your skills meet the basic requirements!"
                )

            # Learning roadmap
            st.header("📚 Your Learning Roadmap")

            learning_steps = get_roadmap(predicted_career)

            for number, step in enumerate(
                learning_steps, start=1
            ):
                st.write(f"{number}. {step}")

            st.divider()

            st.info(
                "This is an educational demonstration. "
                "Career recommendations depend on the "
                "small demo dataset and are not guaranteed."
            )

        except Exception as error:
            st.error(f"An error occurred: {error}")
            st.write("Please check your model and project files.")

st.divider()

st.caption("AI Career Guidance System | Python + Machine Learning")
