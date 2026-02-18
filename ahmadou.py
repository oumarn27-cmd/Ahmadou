import streamlit as st

# Configuration de la page
st.set_page_config(
    page_title="CV - El Hadji Oumar Ndiaye",
    page_icon="📄",
    layout="wide"
)

# Titre principal
st.title("📄 El Hadji Oumar Ndiaye")

# Informations de contact en colonnes
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.write("📍 Hann Maristes 2, Dakar")
with col2:
    st.write("📞 77 240 25 20")
with col3:
    st.write("✉️ elhadjiouamrandiaye338@gmail.com")
with col4:
    st.write("🎂 20 ans")

# Séparateur
st.markdown("---")

# Objectif professionnel
st.subheader("🎯 Objectif professionnel")
st.markdown("""
Étudiant en BTS Géomatique au CEDT Le G15 de Dakar, je recherche un stage académique en géomatique afin de mettre en pratique mes compétences en cartographie, analyse spatiale et collecte de données terrain. Motivé, rigoureux et orienté résultats, je souhaite contribuer efficacement aux projets d’aménagement et de gestion territoriale.
""")

# Formation
st.subheader("📘 Formation")
col1, col2 = st.columns(2)
with col1:
    st.markdown("**BTS Géomatique** (2024 – En cours)")
    st.markdown("CEDT Le G15 – Dakar")
    st.markdown("""
    - Cartographie numérique
    - Systèmes d’Information Géographique (SIG)
    - Topographie
    - Analyse spatiale
    """)
with col2:
    st.markdown("**Baccalauréat** (2023 – 2024)")
    st.markdown("Collège Notre Dame du Liban – Dakar")

# Expérience professionnelle
st.subheader("💼 Expérience professionnelle")
st.markdown("**Stage – Mécanique Automobile (Froid & Climatisation)**")
st.markdown("""
- Diagnostic technique et résolution de pannes
- Maintenance préventive et corrective
- Travail en équipe et respect des délais
- Application des normes de sécurité

*Même si ce n’est pas en géomatique, cela montre discipline, technicité et rigueur.*
""")

# Compétences techniques
st.subheader("🛠️ Compétences techniques en géomatique")
st.markdown("""
- **QGIS** : création et analyse de cartes thématiques
- **ArcGIS** : gestion et traitement de données spatiales
- **AutoCAD** : dessin technique et plans
- **Collecte GPS** : relevés terrain et géoréférencement
- **Traitement et organisation de bases de données**
- **Microsoft Word, Excel, PowerPoint** : rédaction et présentation de rapports techniques
""")

# Compétences transversales
st.subheader("🤝 Compétences transversales")
st.markdown("""
- Analyse et esprit critique
- Organisation et gestion du temps
- Travail en équipe
- Leadership
- Communication professionnelle
""")

# Langues
st.subheader("🗣️ Langues")
st.markdown("""
- **Français** : Courant
- **Wolof** : Courant
- **Anglais** : Intermédiaire
""")

# Pied de page
st.markdown("---")
st.caption("CV mis à jour - 2025")