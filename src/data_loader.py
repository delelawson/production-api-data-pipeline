import json
from pathlib import Path


def load_posts(file_path: Path):
    """
    Load posts data from a JSON file.
    """

    with open(file_path, "r", encoding="utf-8") as file:
        posts = json.load(file)

    return posts