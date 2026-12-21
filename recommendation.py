
import pickle
import pandas as pd

def recommend_career(python, java, sql, maths, problem_solving):

    # Load trained model
    with open("career_model.pkl", "rb") as file:
        model = pickle.load(file)

    # Student skills
    student_data = pd.DataFrame([{
        "Python": python,
        "Java": java,
        "SQL": sql,
        "Maths": maths,
        "Problem_Solving": problem_solving
    }])

    # Predict career
    prediction = model.predict(student_data)

    return prediction[0]
