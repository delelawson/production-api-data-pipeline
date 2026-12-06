
import json

import pytest

from src.data_loader import load_posts


def test_load_posts_success(tmp_path):
    posts = [
        {"userId": 1, "id": 1, "title": "Post A", "body": "Body A"},
        {"userId": 2, "id": 2, "title": "Post B", "body": "Body B"},
    ]

    file_path = tmp_path / "posts.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(posts, file)

    result = load_posts(file_path)

    assert result == posts
    assert len(result) == 2


def test_load_posts_file_not_found(tmp_path):
    file_path = tmp_path / "missing.json"

    with pytest.raises(FileNotFoundError):
        load_posts(file_path)


def test_load_posts_invalid_json(tmp_path):
    file_path = tmp_path / "invalid.json"

    file_path.write_text(
        "{invalid json content",
        encoding="utf-8"
    )

    with pytest.raises(json.JSONDecodeError):
        load_posts(file_path)
