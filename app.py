import streamlit as st
import pickle
import os
import gdown

# Google Drive file ID
URL = f"https://drive.google.com/file/d/1tMsyFu17Nmz0CqBCywOtyS0E-bx1XLrI/view?usp=drive_link"

# Check if file exists, if not download
if not os.path.exists("similarity.pkl"):
    with st.spinner("Downloading similarity.pkl... please wait"):
        gdown.download(URL, "similarity.pkl", quiet=False)

# Load files
movies_list = pickle.load(open("movies.pkl","rb"))
similarity = pickle.load(open("similarity.pkl","rb"))

st.title("Movie Recommender System")


def recommend(movie_name):
    idx = movies_list[movies_list["name"] == movie_name].index[0]
    scores = list(enumerate(similarity[idx]))
    sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:6]
    print(f"\nMovies similar to '{movie_name}':")
    recommend_movies=[]
    for i in sorted_scores:
        recommend_movies.append(movies_list.iloc[i[0]]["name"])
    return recommend_movies

option = st.selectbox(
    "How would you like to be contacted?",
    movies_list["name"].values
)

if st.button("Recommend", type="primary"):
    recommendation = recommend(option)
    for i in recommendation:
        st.write(i)

