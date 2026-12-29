import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("placementdata.csv")

# Select input features
X = df[[
    "CGPA",
    "Internships",
    "Projects",
    "Workshops/Certifications",
    "AptitudeTestScore",
    "SoftSkillsRating"
]]

# Select output
y = df["PlacementStatus"]

# Divide data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2,
    random_state=42, stratify=y
)

# Create machine learning model
model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000)
)

# Train the model
model.fit(X_train, y_train)

# Make predictions
predictions = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, predictions)

print("Model trained successfully!")
print("Model Accuracy:", round(accuracy * 100, 2), "%")

# New student details
student = pd.DataFrame([{
    "CGPA": 8.5,
    "Internships": 2,
    "Projects": 3,
    "Workshops/Certifications": 2,
    "AptitudeTestScore": 85,
    "SoftSkillsRating": 4.5
}])

# Predict placement
result = model.predict(student)

# Calculate placement probability
probability = model.predict_proba(student)
placed_index = list(model.classes_).index("Placed")

print("Prediction:", result[0])
print("Placement Probability:",
      round(probability[0][placed_index] * 100, 2), "%")
import joblib

joblib.dump(model, "placement_model.pkl")

print("Model saved successfully!")

