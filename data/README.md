# 🎬📚 Movie & Book Recommendation System

Pick a movie or a book you like and get similar ones. The project uses content-based filtering for movies and books, and collaborative filtering for books.

**🔗 Live app: [Open the recommender](https://recommendation-system-hjgagjkmkbunfotsjsnxpd.streamlit.app/)**

![Popular movies](images/movies.png)

## Features

- Search 4,803 movies and 10,000 books
- **Because you liked**: items with similar genres, people and keywords
- **Readers also liked**: books rated by the same readers
- Popular picks for new visitors, ranked by a weighted rating
- Movie posters from TMDB; the app still works when they are unavailable

![Popular books](images/books.png)

![Readers also liked](images/readers.png)

## How it works

| Recommender | Idea | Method |
|---|---|---|
| Popularity | A high rating counts more when many people voted | Weighted rating |
| Content-based | Similar descriptions mean similar items | TF-IDF + cosine similarity |
| Collaborative | Books rated by the same readers are related | Sparse item-user matrix + cosine similarity |

Only the 20 closest neighbours of each item are stored, not the full similarity table. This keeps both model files under 10 MB.

## Results

Measured on 500 users. Each recommender got one book the user liked and tried to find the others. The collaborative model was trained without these users to avoid data leakage.

| Recommender | Precision@10 | Recall@10 |
|---|---|---|
| Content-based | 0.105 | 0.079 |
| **Collaborative** | **0.142** | **0.105** |

## Limitations

- The movie data ends around 2017, so newer movies are missing.
- The ratings file has at most 100 ratings per book, so results on real traffic may differ.
- Collaborative filtering cannot recommend a book that nobody has rated (cold start).
- There is no user-level rating data for movies, so they use content-based filtering only.

## Project structure

```
app/                 Streamlit website
src/                 Data loading, cleaning and features
src/recommenders/    Popularity, content-based and collaborative models
notebooks/           Exploration and evaluation
tests/               Unit tests (pytest)
models/              Trained models
main.py              Builds and saves the models
```

## Run it locally

Python 3.12 is recommended.

```
git clone https://github.com/Waseemraza56/recommendation-system.git
cd recommendation-system
python -m pip install -r requirements.txt
python -m streamlit run app/streamlit_app.py
```

For movie posters, create `.streamlit/secrets.toml` with your own TMDB key:

```toml
TMDB_API_KEY = "your_key"
```

To rebuild the models, download the data as described in [data/README.md](data/README.md) and run `python main.py`. Run the tests with `python -m pytest`.

## Data credits

- Movies: [TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata). This product uses the TMDB API but is not endorsed or certified by TMDB.
- Books: [goodbooks-10k](https://www.kaggle.com/datasets/zygmunt/goodbooks-10k), CC BY-SA 4.0.

## Author

**Waseem Raza**, B.Tech CSE (AI/ML), IILM University
[GitHub](https://github.com/Waseemraza56) · [LinkedIn](https://www.linkedin.com/in/waseemraza56)
