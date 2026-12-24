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



# Tags with any of these words describe the reader, not the book.
# "" catches junk tags such as "-" and "--1-".
PERSONAL_WORDS = {
    "", "read", "reads", "reading", "own", "owned", "my", "i",
    "favorite", "favorites", "favourite", "favourites",
    "kindle", "e", "ebook", "ebooks", "audio", "audiobook", "audiobooks",
    "library", "club", "series", "default", "wish", "list", "buy", "shelf",
}

SAME_TAG = {
    "ya": "young-adult",
    "sci-fi": "science-fiction",
    "scifi": "science-fiction",
    "dystopian": "dystopia",
        "classic": "classics",
}


def is_useful_tag(tag):
    """Return True if no word in the tag is a personal word."""
    return not PERSONAL_WORDS & set(str(tag).split("-"))


def get_book_genres(book_tags, n=10):
    """Return the n most used useful tags for every book."""
    useful = book_tags[book_tags["tag_name"].apply(is_useful_tag)].copy()
    useful["tag_name"] = useful["tag_name"].replace(SAME_TAG)
    useful = useful.sort_values("count", ascending=False)
    useful = useful.drop_duplicates(["goodreads_book_id", "tag_name"])
    top = useful.groupby("goodreads_book_id").head(n)
    return top.groupby("goodreads_book_id")["tag_name"].apply(list)


def clean_books(books, book_tags):
    """Keep only the useful book columns and attach genres."""
    genres = books["goodreads_book_id"].map(get_book_genres(book_tags))

    return pd.DataFrame(
        {
            "id": books["id"],
            "title": books["title"],
            "year": books["original_publication_year"].astype("Int64"),
            "authors": books["authors"].str.split(", "),
            "genres": genres.apply(lambda g: g if isinstance(g, list) else []),
            "average_rating": books["average_rating"],
            "ratings_count": books["ratings_count"],
            "image_url": books["image_url"],
        }
    )
