"""Load the raw datasets safely."""

import pandas as pd

from src.config import CREDITS_FILE, MOVIES_FILE


def read_csv_safely(path):
    """Read a CSV file, with a clear message if it is missing."""
    if not path.exists():
        raise FileNotFoundError(f"{path} not found. See data/README.md.")
    return pd.read_csv(path)


def load_movies():
    """Return one table with movie details, cast and crew."""
    movies = read_csv_safely(MOVIES_FILE)
    credits = read_csv_safely(CREDITS_FILE)

    credits = credits.drop(columns="title").rename(columns={"movie_id": "id"})
    return movies.merge(credits, on="id", how="inner", validate="one_to_one")