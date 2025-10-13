import streamlit as st
import joblib
import numpy as np

# Load the model
model = joblib.load('regression.joblib')

# Title
st.title("🏠 House Price Prediction")
st.write("Enter the house characteristics to get a price prediction")

# Create input fields (matching the actual features)
size = st.number_input("Size (in square meters)", min_value=0, value=100, step=10)
nb_rooms = st.number_input("Number of rooms", min_value=0, value=3, step=1)
garden = st.number_input("Has a garden? (0 = No, 1 = Yes)", min_value=0, max_value=1, value=0, step=1)

# Predict button
if st.button("Predict Price"):
    # Prepare the input (order matters: size, nb_rooms, garden)
    input_data = np.array([[size, nb_rooms, garden]])
    
    # Make prediction
    prediction = model.predict(input_data)[0]
    
    # Display result
    st.success(f"Predicted Price: €{prediction:,.2f}")
    st.write(f"For a house with {size}m², {nb_rooms} rooms, {'with' if garden else 'without'} a garden")