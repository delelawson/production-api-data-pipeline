
import pandas as pd


def transform_posts(posts):
    """
    Convert posts into a DataFrame and create
    a title length column.
    """

    df = pd.DataFrame(posts)

    # Handle empty input
    if df.empty:
        df["title_length"] = pd.Series(dtype="int64")
        return df

    df["title_length"] = df["title"].str.len()

    return df
