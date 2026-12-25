"""The website: movie and book recommendations in two tabs."""

import sys
from pathlib import Path

import joblib
import streamlit as st

sys.path.append(str(Path(__file__).resolve().parent.parent))
from app.posters import add_posters
from app.ui_components import show_cards

from src.config import MODELS_DIR


@st.cache_resource
def load_recommenders(name):
    return joblib.load(MODELS_DIR / f"{name}_recommender.pkl")


def show_section(name):
    """Show the search box and the results for movies or books."""
    recommenders = load_recommenders(name)

    title = st.selectbox(
        f"Choose a {name} you like",
        recommenders["similar"].items["title"],
        index=None,
        placeholder="Type to search...",
    )

    if title is None:
        st.subheader(f"Popular {name}s")
        results = recommenders["popular"].recommend()
    else:
        st.subheader(f"Because you liked {title}")
        results = recommenders["similar"].recommend(title)

    if name == "movie":
        with st.spinner("Loading posters..."):
            results = add_posters(results)
    show_cards(results)
    
    if title is not None and "readers" in recommenders:
        st.subheader("Readers also liked")
        show_cards(recommenders["readers"].recommend(title, k=5))



st.set_page_config(page_title="Movie & Book Recommender", layout="wide")
st.title("Movie & Book Recommender")

movies_tab, books_tab = st.tabs(["Movies", "Books"])
with movies_tab:
    show_section("movie")
with books_tab:
    show_section("book")
st.caption("This product uses the TMDB API but is not endorsed or certified by TMDB.")
