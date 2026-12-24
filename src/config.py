"""Central configuration: all paths and settings in one place."""
from pathlib import Path
#  config.py is in src/ , so going up to lavels gives the project root 
PROJECT_ROOT = Path(__file__).resolve().parent.parent
# _ _ _ _ _ Data folders _ _ _ _ _
DATA_DIR =PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
RAW_MOVIES_DIR =RAW_DIR / "movies"
RAW_BOOKS_DIR = RAW_DIR / "books"
MOVIES_FILE = RAW_MOVIES_DIR / "tmdb_5000_movies.csv"
CREDITS_FILE = RAW_MOVIES_DIR / "tmdb_5000_credits.csv"
BOOKS_FILE = RAW_BOOKS_DIR / "books.csv"
BOOK_TAGS_FILE = RAW_BOOKS_DIR / "book_tags.csv"
TAGS_FILE = RAW_BOOKS_DIR / "tags.csv"
RATINGS_FILE = RAW_BOOKS_DIR / "ratings.csv"
PROCESSED_DIR = DATA_DIR / "processed"

#  _ _ _ _Model folder _ _ _ _
MODELS_DIR = PROJECT_ROOT / "models"

# ---- Recommendation settings ----
TOP_K = 10          # how many recommendations to show the user
N_NEIGHBOURS = 20   # how many similar items to store per item
RANDOM_STATE = 42   # fixed seed so results are reproducible

def load_ratings():
    """Return one rating per user and book."""
    ratings = read_csv_safely(RATINGS_FILE)
    return ratings.drop_duplicates(["user_id", "book_id"])
