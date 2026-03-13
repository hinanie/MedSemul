import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("data/insurance_data.csv")

st.title("📊 Dashboard des frais médicaux")

st.write("Analyse des facteurs influençant les coûts médicaux")

# -------------------------
# Graphique 1 Age vs Charges
# -------------------------

fig_age = px.scatter(
    df,
    x="age",
    y="charges",
    color="smoker",
    size="bmi",
    hover_data=["region"],
    title="Relation entre l'âge et les frais médicaux"
)

st.plotly_chart(fig_age, use_container_width=True)

# -------------------------
# Graphique 2 BMI vs Charges
# -------------------------

fig_bmi = px.scatter(
    df,
    x="bmi",
    y="charges",
    color="smoker",
    size="age",
    hover_data=["region"],
    title="Relation entre l'IMC et les frais médicaux"
)

st.plotly_chart(fig_bmi, use_container_width=True)

# -------------------------
# Graphique 3 Fumeur vs Non Fumeur
# -------------------------

fig_smoker = px.box(
    df,
    x="smoker",
    y="charges",
    color="smoker",
    title="Impact du tabagisme sur les frais médicaux"
)

st.plotly_chart(fig_smoker, use_container_width=True)

# -------------------------
# Graphique 4 Distribution
# -------------------------

fig_dist = px.histogram(
    df,
    x="charges",
    nbins=40,
    color="smoker",
    title="Distribution des frais médicaux"
)

st.plotly_chart(fig_dist, use_container_width=True)