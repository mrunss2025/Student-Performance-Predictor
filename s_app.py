import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("student_model.pkl", "rb"))

st.title("🎓 AI Student Performance Predictor")

# -----------------------------
# Inputs (MATCH TRAINING FEATURES)
# -----------------------------

study_hours = st.number_input("Study Hours per Day", 0.0, 15.0, step=0.5)
attendance = st.number_input("Attendance Percentage", 0, 100)
previous_score = st.number_input("Previous Exam Score", 0, 100)

internet_access = st.selectbox(
    "Internet Access at Home?",
    ["Yes", "No"]
)

extra_classes = st.selectbox(
    "Attending Extra Classes?",
    ["Yes", "No"]
)

# Convert Yes/No to 1/0
internet_access = 1 if internet_access == "Yes" else 0
extra_classes = 1 if extra_classes == "Yes" else 0

# -----------------------------
# Prediction
# -----------------------------
if st.button("Predict Performance"):

    input_data = np.array([[study_hours,
                            attendance,
                            previous_score,
                            internet_access,
                            extra_classes]])

    prediction = model.predict(input_data)[0]

    st.subheader("📊 Predicted Final Score")
    st.success(round(prediction, 2))

    # AI Advice Logic
    if prediction >= 85:
        advice = "🌟 Outstanding performance! Maintain your consistency."
    elif prediction >= 70:
        advice = "👍 Very good! Focus on revision for higher excellence."
    elif prediction >= 55:
        advice = "📘 Good effort. Improve weak subjects."
    elif prediction >= 40:
        advice = "⚠️ Average. Increase study discipline."
    else:
        advice = "🚨 Needs improvement. Create structured study plan."

    st.subheader("🤖 AI Academic Advice")
    st.info(advice)
