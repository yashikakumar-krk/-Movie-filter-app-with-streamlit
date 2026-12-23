# movie_app.py
import streamlit as st
import pandas as pd

# Load movie data
@st.cache_data
def load_data():
    df = pd.read_csv("movies.csv")  # make sure this CSV is in the same folder
    return df

df = load_data()

st.title("Movie App")

# Sidebar filters
st.sidebar.header("Filters")

# Genre filter
genres = df['genre'].unique().tolist()
selected_genre = st.sidebar.selectbox("Select Genre", genres)

# Language filter
languages = df['language'].unique().tolist()
selected_language = st.sidebar.selectbox("Select Language", languages)

# Year filter
years = df['year'].unique().tolist()
selected_year_range = st.sidebar.slider(
    "Select Year Range",
    min_value=int(min(years)),
    max_value=int(max(years)),
    value=(int(min(years)), int(max(years)))
)

# Filter data based on selections
filtered_df = df[
    (df['genre'] == selected_genre) &
    (df['language'] == selected_language) &
    (df['year'] >= selected_year_range[0]) &
    (df['year'] <= selected_year_range[1])
]

st.header("Movies List")

if filtered_df.empty:
    st.write("No movies found for this selection.")
else:
    for index, row in filtered_df.iterrows():
        st.write(f"**{row['title']}** ({row['year']}) - {row['language']}")