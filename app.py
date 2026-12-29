import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go

st.set_page_config(
    page_title="PlaceWise",
    page_icon="🎓",
    layout="wide"
)

# Load trained model
model = joblib.load("placement_model.pkl")

# Website design
st.markdown("""
<style>
.stApp {
    background-color: #F8F7FC;
}

h1, h2, h3 {
    color: #7048C8 !important;
}

.stApp p, .stApp label {
    color: #403853;
}

.stButton > button {
    background-color: #7048C8;
    border-radius: 12px;
    border: none;
    width: 100%;
    padding: 14px;
}

.stButton > button p {
    color: white !important;
}

.stButton > button:hover {
    background-color: #5935A8;
}
</style>
""", unsafe_allow_html=True)

# Website heading
st.title("🎓 PlaceWise")
st.subheader("AI-Powered Student Placement Predictor")

st.write(
    "Explore your placement potential and discover "
    "areas where you can improve."
)

st.divider()

# Student inputs
st.subheader("Your Academic Profile")

col1, col2 = st.columns(2)

with col1:
    cgpa = st.slider("CGPA", 6.5, 9.1, 8.0, 0.1)

    internships = st.slider(
        "Internships", 0, 2, 1
    )

    projects = st.slider(
        "Projects", 0, 3, 2
    )

with col2:
    certificates = st.slider(
        "Workshops & Certifications", 0, 3, 2
    )

    aptitude = st.slider(
        "Aptitude Test Score", 0, 100, 75
    )

    skills = st.slider(
        "Soft Skills Rating", 3.0, 4.8, 4.0, 0.1
    )

st.write("")

# Prediction button
if st.button("Predict My Placement"):

    student = pd.DataFrame([{
        "CGPA": cgpa,
        "Internships": internships,
        "Projects": projects,
        "Workshops/Certifications": certificates,
        "AptitudeTestScore": aptitude,
        "SoftSkillsRating": skills
    }])

    prediction = model.predict(student)[0]

    index = list(model.classes_).index("Placed")

    probability = model.predict_proba(student)[0][index] * 100

    st.divider()
    st.subheader("Your Prediction Report")

    left, right = st.columns(2)

    with left:

        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=probability,
            number={"suffix": "%", "valueformat": ".1f"},
            title={"text": "Placement Probability"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#7048C8"},
                "bgcolor": "#EDE5FF",
                "borderwidth": 0
            }
        ))

        fig.update_layout(
            height=320,
            paper_bgcolor="rgba(0,0,0,0)",
            font={"color": "#7048C8"}
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:

        if prediction == "Placed":
            st.success("Prediction: Placed")
        else:
            st.warning("Prediction: Not Placed")

        st.subheader("Personalised Suggestions")

        suggestions = []

        if cgpa < 8:
            suggestions.append("Focus on improving your CGPA.")

        if internships < 2:
            suggestions.append("Explore more internship opportunities.")

        if projects < 3:
            suggestions.append("Build more practical projects.")

        if certificates < 2:
            suggestions.append("Complete relevant certifications.")

        if aptitude < 80:
            suggestions.append("Practise aptitude questions regularly.")

        if skills < 4:
            suggestions.append("Work on communication skills.")

        for suggestion in suggestions:
            st.write("✦", suggestion)

        if not suggestions:
            st.write("Your profile looks strong. Practise mock interviews.")

    st.caption(
        "This prediction is an educational estimate based on "
        "the training dataset. Actual placement outcomes may vary."
    )

st.divider()

st.caption("Designed and developed by Dolly Shahi")
