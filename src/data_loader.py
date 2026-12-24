"""Load the raw datasets safely."""

import pandas as pd

from src.config import (
    BOOK_TAGS_FILE, BOOKS_FILE, CREDITS_FILE, MOVIES_FILE, RATINGS_FILE, TAGS_FILE
)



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

def load_books():
    """Return the books table with a clear Goodreads id column."""
    books = read_csv_safely(BOOKS_FILE)
    return books.rename(columns={"book_id": "goodreads_book_id"})


def load_book_tags():
    """Return one row per book and tag, with the tag's name."""
    book_tags = read_csv_safely(BOOK_TAGS_FILE).drop_duplicates()
    tags = read_csv_safely(TAGS_FILE)
    return book_tags.merge(tags, on="tag_id", how="left", validate="many_to_one")

def load_ratings():
    """Return one rating per user and book."""
    ratings = read_csv_safely(RATINGS_FILE)
    return ratings.drop_duplicates(["user_id", "book_id"])
