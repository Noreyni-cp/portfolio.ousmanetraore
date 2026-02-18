import streamlit as st

# Configuration de la page
st.set_page_config(page_title="Mon Portfolio", page_icon="💻", layout="wide")

# Titre principal
st.title("👨‍💻 Lassana Ousmane Traoré")
st.subheader("Aspirant technicien superieur en Géomaticien")

st.markdown("---")

# Section À propos
st.header("👤 À propos de moi")
st.write("""
Je suis étudiant en géomatique passionné par le monde des données en parallele,
les donnes spatiales et la création d'applications interactives avec Python,eagalement je suis aussi entrepreneur
""")

st.markdown("---")

# Section Compétences
st.header("🛠️SIG, CARTOGRAPHIE, PHOTOGRAMETRIE, TELEDETECTION, TOPOGRAPHIE, DEVLOPPEUR")

col1, col2 = st.columns(2)

with col1:
    st.subheader("LOGICIELS")
    st.write("- QGIS/AUTOCAD")
    st.write("- ARCGIS/GOOGLE EARTH")
    st.write("- ERDAS/METASHAPE/")

with col2:
    st.subheader("Module")
    st.write("- Base de donné sql et spatiale")
    st.write("- Georeferencement/jointure")
    st.write("- Création de model 3D/MNT/MNS")

st.markdown("---")

# Section Projets
st.header("🚀 Mes Projets")

st.subheader("📊 Application d’analyse de données")
st.write("""
Application réalisée avec Python et Streamlit permettant
de convertir des nombres.
""")

st.link_button("🔗 Voir l'application", "https://tonlien.streamlit.app")

st.markdown("---")

# Section Contact
st.header("📞 Contact")
st.write("📧 Email : tlassanaousmane@gmail.com")

st.markdown("---")
st.success("Merci pour le temps de lecture🙌")