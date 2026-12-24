"""The common interface that every recommender follows."""

from src.config import TOP_K


class BaseRecommender:
    def fit(self, items):
        """Learn from a table of items and return self."""
        raise NotImplementedError

    def recommend(self, title=None, k=TOP_K):
        """Return a table with the k recommended items."""
        raise NotImplementedError