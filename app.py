import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("pest_model.pkl")

st.title("Smart Rice Shield 🌾")
st.subheader("AI-Based Pest Prediction using Past Conditions")

st.write("Enter past 3 environmental readings")

# Inputs for sliding window
inputs = []

for i in range(3):
    st.markdown(f"### Reading {i+1}")
    temp = st.number_input(f"Temperature {i+1} (°C)", 0.0, 60.0, 30.0)
    humidity = st.number_input(f"Humidity {i+1} (%)", 0.0, 100.0, 60.0)
    co2 = st.number_input(f"CO₂ {i+1} (ppm)", 0.0, 2000.0, 500.0)
    nh3 = st.number_input(f"NH₃ {i+1} (ppm)", 0.0, 100.0, 5.0)
    
    inputs.extend([temp, humidity, co2, nh3])

if st.button("Predict Pest"):
    prediction = model.predict([inputs])
    
    if prediction[0] == 1:
        st.error("⚠️ Pest Infestation Predicted")
    else:
        st.success("✅ Normal Storage Condition")
