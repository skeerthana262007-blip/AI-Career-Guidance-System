
import joblib
import pandas as pd

# Load the trained model
model = joblib.load("career_model.pkl")

def predict_career(python, java, sql, maths, problem_solving):

    student_data = pd.DataFrame([{
        "Python": python,
        "Java": java,
        "SQL": sql,
        "Maths": maths,
        "Problem_Solving": problem_solving
    }])

    prediction = model.predict(student_data)

    return prediction[0]
