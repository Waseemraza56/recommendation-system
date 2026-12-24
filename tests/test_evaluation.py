from src.evaluation import precision_at_k, recall_at_k

RECOMMENDED = ["A", "B", "C", "D", "E"]
LIKED = ["B", "D", "X", "Y"]


def test_precision():
    assert precision_at_k(RECOMMENDED, LIKED, k=5) == 0.4


def test_recall():
    assert recall_at_k(RECOMMENDED, LIKED, k=5) == 0.5


def test_recall_when_nothing_is_liked():
    assert recall_at_k(RECOMMENDED, [], k=5) == 0.0