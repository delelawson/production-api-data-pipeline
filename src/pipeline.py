import json
import logging

from .api_client import fetch_posts
from .config import LOG_DIR, LOG_FILE, PROCESSED_DIR, RAW_FILE, PROCESSED_FILE
from .data_loader import load_posts
from .transformer import transform_posts
from .validator import validate_posts


# Create logs directory
LOG_DIR.mkdir(parents=True, exist_ok=True)


# Configure logging

# Configure logging to both a file and the terminal
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler()
    ],
    force=True
)


logger = logging.getLogger(__name__)


def save_raw_data(posts):
    """
    Save the API response as raw JSON.
    """

    RAW_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(RAW_FILE, "w", encoding="utf-8") as file:
        json.dump(posts, file, indent=4)

    #print(f"Saved raw data to: {RAW_FILE}")
    logger.info(f"Saved raw data to: {RAW_FILE}")


def save_data(df):
    """
    Save the transformed DataFrame to the processed folder.
    """

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    output_file = PROCESSED_FILE

    df.to_csv(output_file, index=False)

    #print(f"Saved processed data to: {output_file}")
    logger.info(f"Saved processed data to: {output_file}")


def run_pipeline():
    """
    Run the complete data pipeline.
    """

    logger.info("Pipeline started.")

    try:
        # 1. Extract data from API
        posts = fetch_posts()

        #print(f"Fetched {len(posts)} posts from API.")
        logger.info(f"Fetched {len(posts)} posts from API.")

        # 2. Save raw data
        save_raw_data(posts)

        # 3. Load raw data
        posts = load_posts(RAW_FILE)

        #print(f"Loaded {len(posts)} posts from raw file.")
        logger.info(f"Loaded {len(posts)} posts from raw file.")

        # 4. Transform data
        df = transform_posts(posts)

        #print(
        #    f"Transformed data: "
        #    f"{df.shape[0]} rows, {df.shape[1]} columns."
        #)
        

        logger.info(
            f"Transformed data: "
            f"{df.shape[0]} rows, {df.shape[1]} columns."
        )

        # 5. Validate data
        validate_posts(df)

        # 6. Save processed data
        save_data(df)

        logger.info("Pipeline completed successfully.")

    except Exception as error:
        logger.exception(f"Pipeline failed: {error}")
        raise


if __name__ == "__main__":
    run_pipeline()