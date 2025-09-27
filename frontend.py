import streamlit as st
import requests
API_URL = "http://localhost:8000/predict"
st.title("Insurance Premium Category Predictor")
st.markdown("Enter your details below:")
#input fields
age = st.number_input("Age", min_value=1, step=1)
weight = st.number_input("Weight (in kg)", min_value=1.0, step=0.1)
height = st.number_input("Height (in meters)", min_value=0.0, step=0.01)
smoker = st.selectbox("Do you smoke?", options=["yes", "no"])
charges = st.number_input("Charges (in USD)", min_value=0.0, step=0.01)

if st.button("Predict"):
    user_input = {
        "age": age,
        "weight": weight,
        "height": height,
        "smoker": smoker,
        "charges": charges
    }
    try:
        response = requests.post(API_URL, json=user_input)
        if response.status_code == 200:
            result = response.json()
            if "predicted_premium" in result and "predicted_category" in result:
                st.success(f"Predicted Insurance Premium: ${result['predicted_premium']}")
                st.info(f"Premium Category: **{result['predicted_category']}**")
            elif "predicted_premium" in result:
                st.success(f"Predicted Insurance Premium: ${result['predicted_premium']}")
            elif "predicted_category" in result:
                st.info(f"Premium Category: **{result['predicted_category']}**")
            else:
                st.success(f"Prediction result: {result}")
        else:
            st.error(f"API Error: {response.status_code} = {response.text}")
    except requests.exceptions.RequestException as e:
        st.error(f"Request Error: {e}")