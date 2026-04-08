import streamlit as st
import pickle

movies_list= pickle.loads( open('movies.pkl','rb').read() )
similarity= pickle.loads( open('similarity.pkl','rb').read() )

def recomentmovie(movies):
    movieindexname = movies_list[movies_list['title'] == movies].index[0]
    distance = list(enumerate(similarity[movieindexname]))
    movielist = sorted(distance, reverse=True, key=lambda x: x[1])[1:10]
    return movielist

st.title("Movie Recommendation Portal")

option = st.selectbox(
    "Select a Movie?",
    (movies_list['title'].values),
)

if st.button("Recommend", type="primary"):
    recommendation=recomentmovie(option)
    for i in recommendation:

        st.write(movies_list.iloc[i[0]]['title'])