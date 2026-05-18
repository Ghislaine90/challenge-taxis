import streamlit as st
import pandas as pd

PRENOM = "GHISLAINE"

st.title(f"🚕 Application Taxis - {PRENOM}")

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/taxis.csv"

df = pd.read_csv(url)

boroughs = df["pickup_borough"].dropna().unique()

choix = st.selectbox(
    "Choisissez un arrondissement",
    boroughs
)

df_filtre = df[df["pickup_borough"] == choix]

images = {
    "Manhattan": "https://upload.wikimedia.org/wikipedia/commons/a/a1/Times_Square_%28HDR%29.jpg",

    "Brooklyn": "https://upload.wikimedia.org/wikipedia/commons/0/0c/Brooklyn_Bridge_Postdlf.jpg",

    "Queens": "https://upload.wikimedia.org/wikipedia/commons/1/1a/Unisphere_Flushing_Meadows.jpg",

    "Bronx": "https://upload.wikimedia.org/wikipedia/commons/0/02/Yankee_Stadium_exterior.jpg",

    "Staten Island": "https://upload.wikimedia.org/wikipedia/commons/7/7d/Staten_Island_Ferry_Whitehall_Terminal.jpg"
}

if choix in images:
    st.image(images[choix])

st.write("Nombre de trajets :", len(df_filtre))

st.write(
    "Distance moyenne :",
    round(df_filtre["distance"].mean(), 2)
)

st.write(
    "Prix moyen :",
    round(df_filtre["fare"].mean(), 2)
)

st.dataframe(df_filtre.head(10))