"""Build the recommenders and save them in the models folder."""

import joblib

from src.config import MODELS_DIR
from src.data_loader import load_book_tags, load_books, load_movies, load_ratings

from src.feature_engineering import add_book_tags, add_movie_tags
from src.recommenders.collaborative import CollaborativeRecommender
from src.preprocessing import clean_books, clean_movies
from src.recommenders.content_based import ContentBasedRecommender
from src.recommenders.popularity import PopularityRecommender


def build(name, items, rating_col, count_col, ratings=None):
    """Fit the recommenders for one kind of item and save them together."""
    recommenders = {
        "popular": PopularityRecommender(rating_col, count_col).fit(items),
        "similar": ContentBasedRecommender().fit(items),
    }
    if ratings is not None:
        recommenders["readers"] = CollaborativeRecommender().fit(items, ratings)
    path = MODELS_DIR / f"{name}_recommender.pkl"
    joblib.dump(recommenders, path, compress=3)
    print(f"Saved {path.name}: {len(items)} items, {path.stat().st_size / 1e6:.1f} MB")


def main():
    movies = add_movie_tags(clean_movies(load_movies()))
    books = add_book_tags(clean_books(load_books(), load_book_tags()))

    MODELS_DIR.mkdir(exist_ok=True)
    build("movie", movies, "vote_average", "vote_count")
    build("book", books, "average_rating", "ratings_count", ratings=load_ratings())
    


if __name__ == "__main__":
    main()