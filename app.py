import streamlit as st
import pickle
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import requests

movies=pickle.load(open('movies.pkl','rb'))
similarity=pickle.load(open('similarity.pkl','rb'))
vectors = pickle.load(open("vectors.pkl", "rb"))


def fetch_poster(movie_id):
     response=requests.get('https://api.themoviedb.org/3/movie/{}?api_key=d6eb6365754c589086a9b6d509a9f068&language=en-US'.format(movie_id))
     data=response.json()
     return "https://image.tmdb.org/t/p/original/"+data['poster_path']

def recomended(movie):
    movie_index=movies[movies['title']==movie].index[0]
    distance=similarity[movie_index]
    movie_list=sorted(list(enumerate(distance)),reverse=True,key=lambda x:x[1])[1:6]
    recomended1=[]

    for i in movie_list:
        recomended1.append(movies.iloc[i[0]].title)
    return recomended1

def recommendeded(movie, movies, vectors, top_n=5):
    # Get index of the selected movie
    movie_index = movies[movies['title'] == movie].index[0]

    # Compute similarity only for this movie
    sim_scores = cosine_similarity([vectors[movie_index]], vectors)[0]

    # Get top N most similar movies (skip itself)
    movie_list = np.argsort(sim_scores)[::-1][1:top_n+1]

    # Collect recommendations
    recommended1=[]
    poster_fetch=[]
    #recommended1 = [movies.iloc[i].title for i in movie_list]
    for i in movie_list:
         movie_id=movies.iloc[i].movie_id
         recommended1.append(movies.iloc[i].title)
         poster_fetch.append(fetch_poster(movie_id))
    return recommended1,poster_fetch



st.title("Movie Recomeder System")
select_movie_name=st.selectbox('Enter a Movie Name ',(movies['title'].values))
if st.button("Recommend"):
      recommended_movie_names,recommended_movie_posters=recommendeded(select_movie_name,movies,vectors) 
      col1, col2, col3, col4, col5 = st.columns(5)
      with col1:
         st.text(recommended_movie_names[0])
         st.image(recommended_movie_posters[0])
      with col2:
         st.text(recommended_movie_names[1])
         st.image(recommended_movie_posters[1])

      with col3:
         st.text(recommended_movie_names[2])
         st.image(recommended_movie_posters[2])
      with col4:
         st.text(recommended_movie_names[3])
         st.image(recommended_movie_posters[3])
      with col5:
         st.text(recommended_movie_names[4])
         st.image(recommended_movie_posters[4])

      #for i in recomendation:
       #    st.write(i)