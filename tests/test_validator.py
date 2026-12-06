
import pandas as pd
import pytest

from src.validator import validate_posts


def create_valid_posts():
    """Create a small, valid DataFrame for testing."""
    return pd.DataFrame({
        "userId": [1, 1, 2],
        "id": [1, 2, 3],
        "title": ["Post A", "Post B", "Post C"],
        "body": ["Body A", "Body B", "Body C"],
        "title_length": [6, 6, 6]
    })


def test_valid_posts_pass_validation():
    df = create_valid_posts()

    validate_posts(df)


def test_missing_values_fail_validation():
    df = create_valid_posts()
    df.loc[0, "title"] = None

    with pytest.raises(
        ValueError,
        match="missing values detected"
    ):
        validate_posts(df)


def test_duplicate_rows_fail_validation():
    df = create_valid_posts()
    df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

    with pytest.raises(
        ValueError,
        match="duplicate rows detected"
    ):
        validate_posts(df)


def test_duplicate_post_ids_fail_validation():
    df = create_valid_posts()
    df.loc[2, "id"] = 2

    with pytest.raises(
        ValueError,
        match="duplicate post IDs detected"
    ):
        validate_posts(df)


def test_empty_dataframe_fails_validation():
    df = pd.DataFrame(
        columns=[
            "userId",
            "id",
            "title",
            "body",
            "title_length"
        ]
    )

    with pytest.raises(
        ValueError,
        match="empty"
    ):
        validate_posts(df)
