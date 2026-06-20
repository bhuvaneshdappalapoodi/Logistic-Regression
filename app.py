import streamlit as st
import pickle
import numpy as np

model = pickle.load(
    open('diabetes_model.pkl','rb'))

st.title("Diabetes Prediction")

Pregnancies = st.number_input("Pregnancies")
Glucose = st.number_input("Glucose")
BloodPressure = st.number_input("Blood Pressure")
SkinThickness = st.number_input("Skin Thickness")
Insulin = st.number_input("Insulin")
BMI = st.number_input("BMI")
DiabetesPedigreeFunction = st.number_input("DPF")
Age = st.number_input("Age")

if st.button("Predict"):

    data = np.array([[Pregnancies,
                      Glucose,
                      BloodPressure,
                      SkinThickness,
                      Insulin,
                      BMI,
                      DiabetesPedigreeFunction,
                      Age]])

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.success("Diabetic")
    else:
        st.success("Non-Diabetic")
