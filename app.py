import streamlit as st
import yaml
import streamlit_authenticator as stauth
from yaml.loader import SafeLoader

# charger la configuration
with open("config.yaml") as file:
    config = yaml.load(file, Loader=SafeLoader)

authenticator = stauth.Authenticate(
    config["credentials"],
    config["cookie"]["name"],
    config["cookie"]["key"],
    config["cookie"]["expiry_days"]
)

# formulaire de login
authenticator.login(location="main")

authentication_status = st.session_state.get("authentication_status")
name = st.session_state.get("name")

# ------------------------
# AUTHENTIFICATION
# ------------------------

if authentication_status:

    authenticator.logout("Logout", "sidebar")
    st.sidebar.write(f"Bienvenue {name}")

    st.title("Health InsurTech")

    # ------------------------
    # CONSENTEMENT RGPD
    # ------------------------

    st.subheader("Consentement RGPD")

    consent = st.checkbox(
        "J'accepte que mes données soient utilisées uniquement pour estimer mes frais médicaux."
    )

    if not consent:
        st.warning("Veuillez accepter le consentement RGPD pour continuer.")
        st.stop()

    st.success("Consentement accepté. Vous pouvez utiliser l'application.")

elif authentication_status is False:
    st.error("Nom d'utilisateur ou mot de passe incorrect")

elif authentication_status is None:
    st.warning("Veuillez entrer vos identifiants")