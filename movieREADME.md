# Movie Filter App with Streamlit

A simple Python Streamlit app that allows users to **filter and explore movies** based on genre, language, and release year.

## Features

- Filter movies by **Genre** (Action, Comedy, Romance, Drama, Thriller, Horror, Animation)  
- Filter movies by **Language** (Telugu, Hindi, Tamil, Kannada, English, Japanese, Korean, Thai)  
- Select a **Year Range** to view movies released within that timeline  
- Displays the filtered list of movies dynamically  

## Dataset

The app uses a dataset `movies.csv` with the following columns:

- `title` – Movie name  
- `genre` – Movie genre  
- `language` – Movie language  
- `year` – Year of release  

The dataset contains **150+ movies** across multiple genres and languages.

## Installation

1. Clone the repository or download the files.  
2. Make sure Python 3.x is installed.  
3. Install required packages:

```bash
pip install pandas streamlit