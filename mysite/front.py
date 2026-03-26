import streamlit as st
import requests

api_url = "http://127.0.0.1:8001/predict/"

st.title("Diabetes Predictor")

pregnancies = st.number_input('Pregnancies', value=0)
glucose = st.number_input('Glucose', value=0)
blood_pressure = st.number_input('Blood Pressure', value=0)
skin_thickness = st.number_input('Skin Thickness', value=0)
insulin = st.number_input('Insulin', value=0.0)
bmi = st.number_input('BMI', value=0.0)
diabetes_pedigree_function = st.number_input('Diabetes Pedigree Function', value=0.0, format="%.3f")
age = st.number_input('Age', value=0)

data = {
    "Pregnancies": pregnancies,
    "Glucose": glucose,
    "BloodPressure": blood_pressure,
    "SkinThickness": skin_thickness,
    "Insulin": insulin,
    "BMI": bmi,
    "DiabetesPedigreeFunction": diabetes_pedigree_function,
    "Age": age
}

if st.button('Predict'):
    try:
        answer = requests.post(api_url, json=data, timeout=10)

        if answer.status_code == 200:
            result = answer.json()
            st.success(f"Prediction: {result['prediction']}")
        else:
            st.error(f"API Error: {answer.status_code}")

    except requests.exceptions.RequestException:
        st.error("Failed to connect to FastAPI ")