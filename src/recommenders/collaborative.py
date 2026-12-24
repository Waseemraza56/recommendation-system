"""Recommend books that were rated by the same users."""

import pandas as pd
from scipy.sparse import csr_matrix

from src.recommenders.neighbours import NeighbourRecommender


class CollaborativeRecommender(NeighbourRecommender):
    def fit(self, items, ratings):
        row_of = pd.Series(range(len(items)), index=items["id"])
        rows = ratings["book_id"].map(row_of)
        columns = ratings["user_id"].astype("category").cat.codes

        shape = (len(items), ratings["user_id"].nunique())
        matrix = csr_matrix((ratings["rating"].astype(float), (rows, columns)), shape=shape)
        return self.fit_matrix(items, matrix)