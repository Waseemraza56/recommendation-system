"""Fetch movie posters from TMDB."""

import requests
import streamlit as st

API_URL = "https://api.themoviedb.org/3/movie/{}"
IMAGE_URL = "https://image.tmdb.org/t/p/w342"


@st.cache_data(ttl=86400, show_spinner=False)
def get_poster_url(movie_id):
    """Return the poster address, or an empty text if there is none."""
    params = {"api_key": st.secrets["TMDB_API_KEY"]}
    response = requests.get(API_URL.format(movie_id), params=params, timeout=5)
    if response.status_code == 404:
        return ""
    response.raise_for_status()
    path = response.json().get("poster_path")
    return IMAGE_URL + path if path else ""


def add_posters(movies):
    """Add an image_url column. Without posters the app still works."""
    urls = []
    for movie_id in movies["id"]:
        try:
            urls.append(get_poster_url(int(movie_id)))
        except (requests.RequestException, KeyError, FileNotFoundError):
            urls.append("")

    if not any(urls):
        st.info("Posters are not available right now.")
    return movies.assign(image_url=urls)