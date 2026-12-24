"""Measure how good a list of recommendations is."""


def precision_at_k(recommended, relevant, k):
    """Share of the top k recommendations that the user likes."""
    hits = set(recommended[:k]) & set(relevant)
    return len(hits) / k


def recall_at_k(recommended, relevant, k):
    """Share of the items the user likes that are in the top k."""
    if len(relevant) == 0:
        return 0.0
    hits = set(recommended[:k]) & set(relevant)
    return len(hits) / len(relevant)