import pandas as pd
import pytest

from src.recommenders.content_based import ContentBasedRecommender
from src.recommenders.popularity import PopularityRecommender


@pytest.fixture
def items():
    return pd.DataFrame(
        {
            "title": ["Space One", "Space Two", "Love Story", "War Film"],
            "tags": ["space alien ship", "space alien planet", "romance wedding", "war soldier ship"],
            "rating": [8.0, 10.0, 7.0, 6.0],
            "votes": [1000, 1, 500, 300],
        }
    )


def test_most_similar_item_comes_first(items):
    result = ContentBasedRecommender().fit(items).recommend("Space One")
    assert result["title"].iloc[0] == "Space Two"


def test_item_does_not_recommend_itself(items):
    result = ContentBasedRecommender().fit(items).recommend("Space One")
    assert "Space One" not in result["title"].tolist()


def test_no_duplicate_recommendations(items):
    result = ContentBasedRecommender().fit(items).recommend("Space One")
    assert result["title"].is_unique


def test_case_and_spaces_are_ignored(items):
    result = ContentBasedRecommender().fit(items).recommend("  space ONE ", k=2)
    assert len(result) == 2


def test_unknown_title_raises_error(items):
    engine = ContentBasedRecommender().fit(items)
    with pytest.raises(ValueError):
        engine.recommend("Batman")


def test_one_vote_does_not_win(items):
    result = PopularityRecommender("rating", "votes").fit(items).recommend(k=1)
    assert result["title"].iloc[0] == "Space One"

def test_title_with_extra_space_is_found(items):
    items.loc[0, "title"] = "Space One "
    result = ContentBasedRecommender().fit(items).recommend("Space One ")
    assert result["title"].iloc[0] == "Space Two"
    