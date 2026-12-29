# 🎓 PlaceWise — Student Placement Predictor

A machine learning web application that estimates student
placement probability using academic performance, practical
experience and professional skills.

## Features

- Interactive student profile inputs
- Machine learning-based placement prediction
- Placement probability gauge
- Personalised improvement suggestions
- Interactive data visualisations
- Minimal lavender-themed interface

## Model Performance

| Metric | Result |
|--------|--------|
| Dataset Size | 10,000 students |
| Algorithm | Logistic Regression |
| Training Data | 80% |
| Testing Data | 20% |
| Test Accuracy | 78.15% |
| Input Features | 6 |

## Technologies Used

- Python
- Pandas
- Matplotlib
- Scikit-learn
- Streamlit
- Plotly
- Joblib

## Input Features

- CGPA
- Internships
- Projects
- Workshops & Certifications
- Aptitude Test Score
- Soft Skills Rating

## Key Insights

- 41.97% of students in the dataset secured placements.
- Placed students had a higher average CGPA.
- Students with two internships had approximately
  a 70% placement rate.

## How to Run

Install dependencies:

    python3 -m pip install -r requirements.txt

Train the model:

    python3 model.py

Launch the application:

    python3 -m streamlit run app.py

## Dataset

[Placement Prediction Dataset - Kaggle](https://www.kaggle.com/datasets/ruchikakumbhar/placement-prediction-dataset)

## Limitations

Predictions are based on patterns in the training dataset.
They are educational estimates and do not guarantee placement.
Improvement suggestions use predefined rules.

## Author

Dolly Shahi  
Data Science & AI  
Masters' Union
