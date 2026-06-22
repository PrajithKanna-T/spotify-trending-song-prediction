import streamlit as st
import pickle
import pandas as pd

# Load models
trending_model = pickle.load(
    open("../models/trending_model.pkl", "rb")
)

popularity_model = pickle.load(
    open("../models/popularity_model.pkl", "rb")
)

st.title("Spotify Song Popularity Predictor")

st.write(
    "Predict whether a song can become trending using Spotify audio features."
)

# Inputs
acousticness = st.slider("Acousticness", 0.0, 1.0, 0.5)
danceability = st.slider("Danceability", 0.0, 1.0, 0.5)
energy = st.slider("Energy", 0.0, 1.0, 0.5)
instrumentalness = st.slider("Instrumentalness", 0.0, 1.0, 0.0)
liveness = st.slider("Liveness", 0.0, 1.0, 0.2)
loudness = st.slider("Loudness", -60.0, 0.0, -10.0)
speechiness = st.slider("Speechiness", 0.0, 1.0, 0.1)
tempo = st.slider("Tempo", 50.0, 250.0, 120.0)
valence = st.slider("Valence", 0.0, 1.0, 0.5)

input_df = pd.DataFrame([[
    acousticness,
    danceability,
    energy,
    instrumentalness,
    liveness,
    loudness,
    speechiness,
    tempo,
    valence
]], columns=[
    'acousticness',
    'danceability',
    'energy',
    'instrumentalness',
    'liveness',
    'loudness',
    'speechiness',
    'tempo',
    'valence'
])

if st.button("Predict"):

    popularity = popularity_model.predict(input_df)[0]

    trending = trending_model.predict(input_df)[0]

    st.subheader(
        f"Predicted Popularity Score: {round(popularity,2)}"
    )

    if trending:
        st.success("Trending Song")
    else:
        st.warning("Not Trending")