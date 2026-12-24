"""Recommend items whose 'tags' text is similar."""

from sklearn.feature_extraction.text import TfidfVectorizer

from src.recommenders.neighbours import NeighbourRecommender


class ContentBasedRecommender(NeighbourRecommender):
    def fit(self, items):
        matrix = TfidfVectorizer(stop_words="english").fit_transform(items["tags"])
        return self.fit_matrix(items, matrix)