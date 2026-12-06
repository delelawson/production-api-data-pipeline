import logging

import pandas as pd


logger = logging.getLogger(__name__)


def validate_posts(df: pd.DataFrame):
    """
    Validate the posts DataFrame.
    Raises ValueError if validation fails.
    """
    # Check for an empty DataFrame
    if df.empty:
        raise ValueError("Validation failed: empty DataFrame.")
    logger.info(f"Total rows: {len(df)}")
    logger.info(f"Total columns: {len(df.columns)}")

    # Check for missing values
    missing_values = df.isnull().sum()

    logger.info(f"Missing values:\n{missing_values}")

    if missing_values.sum() > 0:
        raise ValueError("Validation failed: missing values detected.")

    # Check for duplicate rows
    duplicate_rows = df.duplicated().sum()

    logger.info(f"Duplicate rows: {duplicate_rows}")

    if duplicate_rows > 0:
        raise ValueError("Validation failed: duplicate rows detected.")

    # Check for duplicate post IDs
    unique_post_ids = df["id"].nunique()

    logger.info(f"Unique post IDs: {unique_post_ids}")

    if unique_post_ids != len(df):
        raise ValueError("Validation failed: duplicate post IDs detected.")

    # Count unique users
    unique_users = df["userId"].nunique()

    logger.info(f"Unique users: {unique_users}")

    logger.info("Validation passed successfully.")


