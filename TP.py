import streamlit as st
import numpy as np

import pandas as pd
import time
st.write( "Hello Streamlit")

#Title and subtitles
st.title("TP estp jour 5 - Streamlit")
st.subheader("liste des fonctionnalités de streamlit")
st.markdown("This is a markdown text. You can use **bold** and *italic* text, as well as [links](https://www.streamlit.io/).")
 
st.sidebar.header("options")
nom = st.sidebar.text_input("Entrez votre nom")
 
if nom:
    st.sidebar.success(f"Bonjour, {nom}!")

# choix dans une liste deroulante 
graph_type = st.sidebar.selectbox("Type de graphique", ["Ligne", "Barres", "Aucun"])

# chargement de fichier
uploaded_file = st.file_uploader("Choisissez un fichier CSV", type="csv")
if uploaded_file is not None:
    st.write("Fichier chargé avec succès !")
    df = pd.read_csv(uploaded_file)  # lecture du fichier csv par pandas
    st.dataframe(df.head()) #affichage du df dans streamlit

    #graphique 
    if graph_type != "Aucun":
        if graph_type == "Ligne":
            st.line_chart(df)
        elif graph_type == "Barres":
            st.bar_chart(df)    

#slider
# slider pour sélectionner une valeur
age = st.slider("Sélectionnez votre âge", 0, 100, 5)
st.write(f"Votre âge est : {age}")

# checkbox
if st.checkbox("Afficher un message secret"):
    st.write("Voici le message secret : Streamlit est génial !")    
 
# spinner pour simuler une tâche en cours
if st.button("Lancer une tâche longue"):
    with st.spinner("Traitement en cours..."):
        time.sleep(5)  # simuler une tâche longue
    st.success("Tâche terminée !")
 
