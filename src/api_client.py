# import json
# import requests
# from pathlib import Path


# API_URL = "https://jsonplaceholder.typicode.com/posts"

# RAW_DATA_PATH = Path("data/raw/posts.json")


# def fetch_data():
#     response = requests.get(API_URL, timeout=30)
#     response.raise_for_status()

#     return response.json()


# def save_raw_data(data):
#     RAW_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)

#     with open(RAW_DATA_PATH, "w", encoding="utf-8") as file:
#         json.dump(data, file, indent=2)


# if __name__ == "__main__":
#     data = fetch_data()

#     print(f"Records received: {len(data)}")

#     save_raw_data(data)

#     print(f"Raw data saved to: {RAW_DATA_PATH}")

import requests

from .config import API_URL, API_TIMEOUT


def fetch_posts():
    """
    Fetch posts from the API.
    """

    try:
        response = requests.get(
            API_URL,
            timeout=API_TIMEOUT
        )

        response.raise_for_status()

        posts = response.json()

        return posts

    except requests.exceptions.RequestException as error:
        print(f"API request failed: {error}")
        raise