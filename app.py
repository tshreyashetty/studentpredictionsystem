import streamlit as st
import joblib
import numpy as np

model = joblib.load("model/student_model.pkl")

st.title("Student Performance Prediction System")

gender = st.number_input("Gender (0-Female,1-Male)")
reading = st.number_input("Reading Score")
writing = st.number_input("Writing Score")

if st.button("Predict"):

    data = np.array([[gender,0,0,0,0,reading,writing]])

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.success("Student Will Pass")
    else:
        st.error("Student Will Fail")