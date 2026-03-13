import streamlit as st
import pandas as pd
import joblib

model = joblib.load("models/model.pkl")
columns = joblib.load("models/columns.pkl")

st.title("Simulation des frais médicaux")

age = st.slider("Age", 18, 80)
bmi = st.slider("BMI", 15.0, 40.0)
children = st.slider("Nombre d'enfants", 0, 5)

sex = st.selectbox("Sexe", ["female", "male"])
smoker = st.selectbox("Fumeur", ["no", "yes"])
region = st.selectbox("Region", ["northeast","northwest","southeast","southwest"])

if st.button("Prédire"):

    data = pd.DataFrame({
        "age":[age],
        "bmi":[bmi],
        "children":[children],
        "sex":[sex],
        "smoker":[smoker],
        "region":[region]
    })

    # encoder comme pendant l'entraînement
    data = pd.get_dummies(data)

    # recréer les colonnes du modèle
    data = data.reindex(columns=columns, fill_value=0)

    prediction = model.predict(data)

    st.success(f"Frais estimés : {prediction[0]:.2f} €")