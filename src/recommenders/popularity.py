"""Recommend the items with the best weighted rating."""

from src.config import TOP_K
from src.recommenders.base import BaseRecommender


class PopularityRecommender(BaseRecommender):
    def __init__(self, rating_col, count_col, quantile=0.90):
        self.rating_col = rating_col
        self.count_col = count_col
        self.quantile = quantile

    def fit(self, items):
        rating = items[self.rating_col]
        count = items[self.count_col]
        m = count.quantile(self.quantile)
        average = rating.mean()

        score = (count / (count + m)) * rating + (m / (count + m)) * average
        self.ranked = items.assign(score=score).sort_values("score", ascending=False)
        return self

    def recommend(self, title=None, k=TOP_K):
        return self.ranked.head(k)