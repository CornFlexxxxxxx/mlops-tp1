import streamlit as st
import requests

st.title("Prédiction du prix de maison")

size = st.number_input("Taille de la maison (m²)", min_value=0, value=100)
nb_rooms = st.number_input("Nombre de chambres", min_value=0, value=3)
garden = st.number_input("Jardin (0 = Non, 1 = Oui)", min_value=0, max_value=1, value=0)

if st.button("Prédire le prix"):
    data = {
        "size": size,
        "nb_rooms": nb_rooms,
        "garden": garden
    }
    
    try:
        response = requests.post("http://localhost:8000/predict", json=data)
        
        if response.status_code == 200:
            prediction = response.json()["y_pred"]
            st.write(f"Prix prédit: **{prediction:,.0f} €**")
        else:
            st.error("Erreur lors de la prédiction")
            
    except requests.exceptions.RequestException:
        st.error("Impossible de se connecter au serveur de prédiction")