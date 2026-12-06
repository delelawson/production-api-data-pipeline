import json
from pathlib import Path
import pandas as pd


# Get the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Location of the raw JSON file
RAW_FILE = BASE_DIR / "data" / "raw" / "posts.json"


# Load JSON data
with open(RAW_FILE, "r", encoding="utf-8") as file:
    posts = json.load(file)


# Convert JSON data into a DataFrame
df = pd.DataFrame(posts)

# Basic Data Quality Checks/Data Validation
print(f"Total rows: {len(df)}")
print(f"Total columns: {len(df.columns)}")

print("\nDataFrame shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

print("\nFirst 5 rows:")
print(df.head())

# Exploring the data
print("\nUnique users:")
print(df["userId"].nunique())

print("\nUnique post IDs:")
print(df["id"].nunique())

print("\nPosts per user:")
print(df["userId"].value_counts().sort_index())

print("\nFirst 3 titles:")
print(df["title"].head(3).to_string(index=False))

# Create a new column containing the length of each title
df["title_length"] = df["title"].str.len()

print("\nTitle length:")
print(df[["id", "title", "title_length"]].head(10))

# Sorting the data: Sort posts by title length from longest to shortest
longest_titles = df.sort_values(
    by="title_length",
    ascending=False
)

print("\nTop 10 longest titles:")
print(
    longest_titles[
        ["id", "userId", "title", "title_length"]
    ].head(10).to_string(index=False)
)
# Calculate title statistics per user
user_summary = (
    df.groupby("userId")
    .agg(
        total_posts=("id", "count"),
        average_title_length=("title_length", "mean"),
        longest_title=("title_length", "max"),
        shortest_title=("title_length", "min")
    )
    .round(2)
)

print("\nUser summary:")
print(user_summary)


# Defining the processed data folder
PROCESSED_DIR = BASE_DIR / "data" / "processed"

# Creat the folder if it doesn't already exist
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


# Saving the transformed posts data
POSTS_OUTPUT = PROCESSED_DIR / "posts_processed.csv"

df.to_csv(POSTS_OUTPUT, index=False)


# Save the user summary
SUMMARY_OUTPUT = PROCESSED_DIR / "user_summary.csv"

user_summary.to_csv(SUMMARY_OUTPUT)


print("\nFiles saved successfully:")
print(POSTS_OUTPUT)
print(SUMMARY_OUTPUT)

# Verify the saved files by reading them back
processed_posts = pd.read_csv(POSTS_OUTPUT)
saved_summary = pd.read_csv(SUMMARY_OUTPUT)


print("\nVerification:")
print(f"Processed posts rows: {len(processed_posts)}")
print(f"Processed posts columns: {processed_posts.columns.tolist()}")

print(f"\nUser summary rows: {len(saved_summary)}")
print(f"User summary columns: {saved_summary.columns.tolist()}")

print("\nFirst 3 rows of saved user summary:")
print(saved_summary.head(3))