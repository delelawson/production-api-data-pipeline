
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from the project's .env file
load_dotenv(BASE_DIR / ".env")

API_URL = os.getenv(
    "API_URL",
    "https://jsonplaceholder.typicode.com/posts"
)
API_TIMEOUT = int(os.getenv("API_TIMEOUT", "10"))

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

RAW_FILE = RAW_DIR / "posts.json"
PROCESSED_FILE = PROCESSED_DIR / "posts_processed.csv"

LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "pipeline.log"
