
import requests
from unittest.mock import Mock, patch

import pytest

from src.api_client import fetch_posts


@patch("src.api_client.requests.get")
def test_fetch_posts_success(mock_get):
    expected_posts = [
        {"userId": 1, "id": 1, "title": "Post A", "body": "Body A"},
        {"userId": 2, "id": 2, "title": "Post B", "body": "Body B"},
    ]

    mock_response = Mock()
    mock_response.json.return_value = expected_posts
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = fetch_posts()

    assert result == expected_posts
    mock_get.assert_called_once()


@patch("src.api_client.requests.get")
def test_fetch_posts_http_error(mock_get):
    mock_response = Mock()
    mock_response.raise_for_status.side_effect = (
        requests.exceptions.HTTPError("500 Server Error")
    )
    mock_get.return_value = mock_response

    with pytest.raises(requests.exceptions.HTTPError):
        fetch_posts()


@patch("src.api_client.requests.get")
def test_fetch_posts_timeout(mock_get):
    mock_get.side_effect = requests.exceptions.Timeout(
        "Request timed out"
    )

    with pytest.raises(requests.exceptions.Timeout):
        fetch_posts()
