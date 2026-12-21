
import pandas as pd
import pickle

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("career_data.csv")

# Separate input and output
X = data.drop("Career", axis=1)
y = data["Career"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
# Create Machine Learning model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("Model training completed!")
print("Model accuracy:", round(accuracy * 100, 2), "%")

# Save trained model
with open("career_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model saved as career_model.pkl")
import joblib

joblib.dump(model, "career_model.pkl")

print("Model saved successfully!")