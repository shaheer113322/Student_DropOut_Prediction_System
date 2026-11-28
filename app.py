import streamlit as st
import pandas as pd

from database import create_database
from auth import signup, login

create_database()

st.set_page_config(
    page_title="Student Dropout Prediction",
    page_icon="🎓",
    layout="wide"
)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""


# LOGIN AND SIGNUP

if not st.session_state.logged_in:

    st.title("🎓 Student Dropout Prediction System")

    page = st.sidebar.selectbox(
        "Select Page",
        ["Login", "Signup"]
    )

    if page == "Signup":

        st.subheader("Create New Account")

        username = st.text_input("Username")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Signup"):

            success, message = signup(
                username, email, password
            )

            if success:
                st.success(message)
            else:
                st.error(message)

    else:

        st.subheader("User Login")

        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Login"):

            if login(email, password):
                st.session_state.logged_in = True
                st.session_state.username = email
                st.rerun()
            else:
                st.error("Invalid email or password.")


# MAIN DASHBOARD

else:

    st.title("Student Dropout Prediction Dashboard")

    st.write(
        "Welcome,", st.session_state.username
    )

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()

    st.divider()

    st.subheader("Student Information")

    col1, col2 = st.columns(2)

    with col1:
        attendance = st.slider(
            "Attendance (%)", 0, 100, 75
        )

        previous_grade = st.number_input(
            "Previous Grade", 0, 100, 70
        )

    with col2:
        study_hours = st.number_input(
            "Study Hours per Week", 0, 60, 10
        )

        age = st.number_input(
            "Student Age", 15, 60, 20
        )

    if st.button("Predict Student Status"):

        # Simulated prediction for assignment stage

        if attendance < 50 or previous_grade < 40:
            prediction = "Dropout"
        elif attendance >= 70 and previous_grade >= 60:
            prediction = "Graduate"
        else:
            prediction = "Enrolled"

        st.subheader("Prediction Result")
        st.success(f"Predicted Status: {prediction}")

    st.divider()

    st.subheader("Sample Student Statistics")

    data = pd.DataFrame({
        "Status": ["Dropout", "Enrolled", "Graduate"],
        "Students": [30, 45, 75]
    })

    st.bar_chart(
        data.set_index("Status")
    )