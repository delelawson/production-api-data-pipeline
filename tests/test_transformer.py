
import pandas as pd

from src.transformer import transform_posts


def test_transform_posts_returns_dataframe():
    posts = [
        {"userId": 1, "id": 1, "title": "Hello World", "body": "Body A"},
        {"userId": 2, "id": 2, "title": "Python", "body": "Body B"},
    ]

    result = transform_posts(posts)

    assert isinstance(result, pd.DataFrame)


def test_transform_posts_creates_title_length():
    posts = [
        {"userId": 1, "id": 1, "title": "Hello World", "body": "Body A"},
        {"userId": 2, "id": 2, "title": "Python", "body": "Body B"},
    ]

    result = transform_posts(posts)

    assert "title_length" in result.columns
    assert result["title_length"].tolist() == [11, 6]


def test_transform_posts_preserves_record_count():
    posts = [
        {"userId": 1, "id": 1, "title": "Hello", "body": "Body A"},
        {"userId": 2, "id": 2, "title": "Python", "body": "Body B"},
    ]

    result = transform_posts(posts)

    assert len(result) == len(posts)


def test_transform_posts_empty_input():
    posts = []

    result = transform_posts(posts)

    assert isinstance(result, pd.DataFrame)
    assert len(result) == 0
    assert "title_length" in result.columns
