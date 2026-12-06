from unittest.mock import patch

import pandas as pd
import pytest

from src.pipeline import run_pipeline



@patch("src.pipeline.save_data")
@patch("src.pipeline.validate_posts")
@patch("src.pipeline.transform_posts")
@patch("src.pipeline.load_posts")
@patch("src.pipeline.save_raw_data")
@patch("src.pipeline.fetch_posts")
def test_run_pipeline_success(
    mock_fetch,
    mock_save_raw,
    mock_load,
    mock_transform,
    mock_validate,
    mock_save
):
    # Arrange: Prepare sample API data
    sample_posts = [
        {
            "userId": 1,
            "id": 1,
            "title": "Hello World",
            "body": "This is a test post."
        },
        {
            "userId": 2,
            "id": 2,
            "title": "Python Testing",
            "body": "Testing our data pipeline."
        }
    ]

    sample_df = pd.DataFrame(sample_posts)

    # Configure the mocked functions
    mock_fetch.return_value = sample_posts
    mock_load.return_value = sample_posts
    mock_transform.return_value = sample_df

    # Act: Execute the pipeline
    run_pipeline()

    # Assert: Verify each stage was called
    mock_fetch.assert_called_once()
    mock_save_raw.assert_called_once_with(sample_posts)
    mock_load.assert_called_once()
    mock_transform.assert_called_once_with(sample_posts)
    mock_validate.assert_called_once_with(sample_df)
    mock_save.assert_called_once_with(sample_df)

@patch("src.pipeline.save_data")
@patch("src.pipeline.validate_posts")
@patch("src.pipeline.transform_posts")
@patch("src.pipeline.load_posts")
@patch("src.pipeline.save_raw_data")
@patch("src.pipeline.fetch_posts")
def test_run_pipeline_api_failure(
    mock_fetch,
    mock_save_raw,
    mock_load,
    mock_transform,
    mock_validate,
    mock_save
):
    # Arrange: Simulate an API failure
    mock_fetch.side_effect = Exception("API unavailable")

    # Act and Assert: Pipeline should raise the error
    with pytest.raises(Exception, match="API unavailable"):
        run_pipeline()

    # Verify that subsequent stages were not executed
    mock_save_raw.assert_not_called()
    mock_load.assert_not_called()
    mock_transform.assert_not_called()
    mock_validate.assert_not_called()
    mock_save.assert_not_called()   

@patch("src.pipeline.save_data")
@patch("src.pipeline.validate_posts")
@patch("src.pipeline.transform_posts")
@patch("src.pipeline.load_posts")
@patch("src.pipeline.save_raw_data")
@patch("src.pipeline.fetch_posts")
def test_run_pipeline_validation_failure(
    mock_fetch,
    mock_save_raw,
    mock_load,
    mock_transform,
    mock_validate,
    mock_save
):
    # Arrange: Prepare sample data
    sample_posts = [
        {
            "userId": 1,
            "id": 1,
            "title": "Hello World",
            "body": "This is a test post."
        }
    ]

    sample_df = pd.DataFrame(sample_posts)

    mock_fetch.return_value = sample_posts
    mock_load.return_value = sample_posts
    mock_transform.return_value = sample_df

    # Simulate validation failure
    mock_validate.side_effect = ValueError(
        "Validation failed: missing values detected."
    )

    # Act and Assert
    with pytest.raises(ValueError, match="missing values detected"):
        run_pipeline()

    # Verify pipeline stopped before saving processed data
    mock_fetch.assert_called_once()
    mock_save_raw.assert_called_once_with(sample_posts)
    mock_load.assert_called_once()
    mock_transform.assert_called_once_with(sample_posts)
    mock_validate.assert_called_once_with(sample_df)
    mock_save.assert_not_called()

@patch("src.pipeline.save_data")
@patch("src.pipeline.validate_posts")
@patch("src.pipeline.transform_posts")
@patch("src.pipeline.load_posts")
@patch("src.pipeline.save_raw_data")
@patch("src.pipeline.fetch_posts")
def test_run_pipeline_empty_api_response(
    mock_fetch,
    mock_save_raw,
    mock_load,
    mock_transform,
    mock_validate,
    mock_save
):
    # Arrange: API returns an empty list
    mock_fetch.return_value = []
    mock_load.return_value = []
    mock_transform.return_value = pd.DataFrame()

    # Simulate validation rejecting the empty DataFrame
    mock_validate.side_effect = ValueError(
        "Validation failed: empty DataFrame."
    )

    # Act and Assert
    with pytest.raises(ValueError, match="empty DataFrame"):
        run_pipeline()

    # Verify pipeline stops before saving processed data
    mock_save_raw.assert_called_once_with([])
    mock_load.assert_called_once()
    mock_transform.assert_called_once_with([])
    mock_validate.assert_called_once()
    mock_save.assert_not_called()