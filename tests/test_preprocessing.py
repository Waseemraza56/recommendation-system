from src.feature_engineering import join_name
from src.preprocessing import get_directors, get_names, is_useful_tag


def test_get_names():
    assert get_names('[{"id": 28, "name": "Action"}]') == ["Action"]


def test_get_names_with_empty_list():
    assert get_names("[]") == []


def test_only_directors_are_kept():
    crew = '[{"name": "A", "job": "Editor"}, {"name": "B", "job": "Director"}]'
    assert get_directors(crew) == ["B"]


def test_join_name():
    assert join_name("Samuel L. Jackson") == "samuelljackson"


def test_personal_tags_are_removed():
    assert is_useful_tag("fantasy")
    assert not is_useful_tag("to-read")