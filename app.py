import streamlit as st
import pickle
import pandas as pd
import numpy as np

movies=pickle.load(open('movies.pkl','rb'))
similarity=pickle.load(open('similarity.pkl','rb'))


def recomended(movie):
    movie_index=movies[movies['title']==movie].index[0]
    distance=similarity[movie_index]
    movie_list=sorted(list(enumerate(distance)),reverse=True,key=lambda x:x[1])[1:6]
    recomended1=[]

    for i in movie_list:
        recomended1.append(movies.iloc[i[0]].title)
    return recomended1



st.title("Movie Recomeder System")
select_movie_name=st.selectbox('Enter a Movie Name ',(movies['title'].values))
if st.button("Recommend"):
      recomendation=recomended(select_movie_name) 
      for i in recomendation:
           st.write(i)