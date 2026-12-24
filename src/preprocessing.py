"""Clean the raw datasets."""

import json

import pandas as pd


def get_names(text):
    """Turn a JSON text column into a list of names."""
    return [item["name"] for item in json.loads(text)]


def get_top_cast(text, n=3):
    """Return the first n actor names."""
    return get_names(text)[:n]


def get_directors(text):
    """Return the names of people whose job is Director."""
    return [person["name"] for person in json.loads(text) if person["job"] == "Director"]


def clean_movies(movies):
    """Keep only the useful columns, cleaned and parsed."""
    release_date = pd.to_datetime(movies["release_date"], errors="coerce")

    return pd.DataFrame(
        {
            "id": movies["id"],
            "title": movies["title"],
            "year": release_date.dt.year.astype("Int64"),
            "overview": movies["overview"].fillna(""),
            "genres": movies["genres"].apply(get_names),
            "keywords": movies["keywords"].apply(get_names),
            "cast": movies["cast"].apply(get_top_cast),
            "directors": movies["crew"].apply(get_directors),
            "vote_average": movies["vote_average"],
            "vote_count": movies["vote_count"],
        }
    )