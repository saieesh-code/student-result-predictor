import streamlit as st
import numpy as np
import pandas as pd
import joblib
import matplotlib.pyplot as plt

# Load model
model = joblib.load("student_model.pkl")

# Load dataset (use your 1200 dataset)
data = pd.read_excel("student_data_1200.xlsx")

# Page config
st.set_page_config(page_title="Student Dashboard", layout="wide")

# Title
st.title("🎓 Student Performance Dashboard")

# Sidebar
st.sidebar.title("Navigation")
option = st.sidebar.radio("Go to", ["📊 Dashboard", "🔮 Prediction"])

# -----------------------------
# 📊 DASHBOARD SECTION
# -----------------------------
if option == "📊 Dashboard":

    st.subheader("📌 Dataset Overview")
    st.write(data.head())

    st.subheader("📈 Basic Statistics")
    st.write(data.describe())

    # -----------------------------
    # Correlation Heatmap
    # -----------------------------
    st.subheader("🔥 Correlation Heatmap")

    corr = data.corr()

    fig, ax = plt.subplots()
    cax = ax.matshow(corr)
    plt.xticks(range(len(corr.columns)), corr.columns, rotation=45)
    plt.yticks(range(len(corr.columns)), corr.columns)
    fig.colorbar(cax)

    st.pyplot(fig)

    # -----------------------------
    # Study Hours vs Score
    # -----------------------------
    st.subheader("📚 Study Hours vs Score")

    fig2, ax2 = plt.subplots()
    ax2.scatter(data["study_hours"], data["score"])
    ax2.set_xlabel("Study Hours")
    ax2.set_ylabel("Score")

    st.pyplot(fig2)

    # -----------------------------
    # Feature Importance
    # -----------------------------
    st.subheader("📊 Feature Importance")

    if hasattr(model, "feature_importances_"):
        importance = model.feature_importances_
        features = ["study_hours","previous_score","sleep_hours","attendance","assignments"]

        fig3, ax3 = plt.subplots()
        ax3.barh(features, importance)
        st.pyplot(fig3)
    else:
        st.warning("Feature importance not available for this model")

    # -----------------------------
    # Insights
    # -----------------------------
    st.subheader("💡 Insights")

    st.info("""
    - Higher study hours generally increase performance
    - Previous scores strongly influence final results
    - Attendance and assignments also play a major role
    - Balanced sleep improves consistency
    """)

# -----------------------------
# 🔮 PREDICTION SECTION
# -----------------------------
elif option == "🔮 Prediction":

    st.subheader("Enter Student Details")

    study_hours = st.slider("Study Hours", 0, 12, 5)
    previous_score = st.slider("Previous Score", 0, 100, 70)
    sleep_hours = st.slider("Sleep Hours", 0, 10, 7)
    attendance = st.slider("Attendance (%)", 0, 100, 85)
    assignments = st.slider("Assignments (%)", 0, 100, 75)

    if st.button("Predict Score"):
        input_data = np.array([[study_hours, previous_score, sleep_hours, attendance, assignments]])
        prediction = model.predict(input_data)[0]

        st.success(f"🎯 Predicted Score: {prediction:.2f}")

        if prediction > 85:
            st.info("🔥 Excellent performance expected!")
        elif prediction > 60:
            st.info("👍 Good performance, keep improving!")
        else:
            st.warning("⚠️ Needs improvement")