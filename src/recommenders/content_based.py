"""Recommend items whose 'tags' text is similar."""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors

from src.config import N_NEIGHBOURS, TOP_K
from src.recommenders.base import BaseRecommender


class ContentBasedRecommender(BaseRecommender):
    def fit(self, items):
        self.items = items.reset_index(drop=True)
        matrix = TfidfVectorizer(stop_words="english").fit_transform(self.items["tags"])

        # +1 because the closest neighbour of every item is the item itself
        n_neighbors = min(N_NEIGHBOURS + 1, len(self.items))
        model = NearestNeighbors(n_neighbors=n_neighbors, metric="cosine")
        distances, self.neighbours = model.fit(matrix).kneighbors(matrix)
        self.scores = 1 - distances

        self.position = {}
        for i, title in enumerate(self.items["title"]):
            self.position.setdefault(title.strip().lower(), i)
        return self

    def recommend(self, title, k=TOP_K):
        key = title.strip().lower()
        if key not in self.position:
            raise ValueError(f"'{title}' not found. Please check the spelling.")

        i = self.position[key]
        pairs = [(j, s) for j, s in zip(self.neighbours[i], self.scores[i]) if j != i][:k]
        rows = self.items.iloc[[j for j, s in pairs]]
        return rows.assign(similarity=[s for j, s in pairs])