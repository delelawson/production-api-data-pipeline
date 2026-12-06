
# Production API Data Pipeline

A Python-based ETL (Extract, Transform, Load) pipeline that retrieves data from a REST API, stores raw JSON records, transforms the data using Pandas, performs data quality validation, and exports the processed results to CSV.

## Project Overview

This project demonstrates the development of a modular and testable data pipeline designed to automate API data extraction, transformation, validation, and storage.

The pipeline retrieves post records from the JSON Placeholder REST API and processes them through a structured ETL workflow.

It also incorporates error handling, environment-based configuration, logging, and automated testing to improve reliability and maintainability.



## Pipeline Architecture

The pipeline follows a modular ETL architecture consisting of six stages:

1. **Extract:** Fetches post records from the JSONPlaceholder REST API using Python Requests.
2. **Store Raw Data:** Saves the original API response as a JSON file for data preservation and traceability.
3. **Load:** Reads the stored JSON data into the processing workflow.
4. **Transform:** Converts the records into a Pandas DataFrame and creates an additional `title_length` column.
5. **Validate:** Performs data quality checks to identify missing values, duplicate records, duplicate post IDs, and empty datasets.
6. **Load Processed Data:** Exports validated records into a structured CSV file.

### Workflow

```text
JSONPlaceholder REST API
          |
          v
    Extract Data
          |
          v
    Save Raw JSON
          |
          v
     Load JSON
          |
          v
   Transform Data
          |
          v
   Validate Data
          |
     +----+----+
     |         |
   Valid     Invalid
     |         |
     v         v
 Save CSV   Raise Error
```

The pipeline uses logging to record execution progress and errors. If extraction or validation fails, the pipeline stops rather than proceeding with invalid data.


## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data transformation and processing |
| Requests | REST API integration |
| JSON | Raw data storage format |
| CSV | Processed data storage format |
| python-dotenv | Environment variable management |
| Logging | Pipeline execution monitoring and error tracking |
| Pytest | Automated unit and integration testing |
| Git & GitHub | Version control and project hosting |

## Key Features

- Automated extraction of records from a REST API.
- Raw JSON data preservation.
- Modular ETL architecture.
- Data transformation using Pandas.
- Data quality validation.
- Detection of missing values and duplicate records.
- Configurable API URL and request timeout through environment variables.
- File and terminal logging.
- Exception handling to prevent invalid data from reaching processed storage.
- Automated unit and integration tests.



## Project Structure

```text
production-api-data-pipeline/
│
├── data/
│   ├── raw/
│   │   └── posts.json
│   │
│   └── processed/
│       └── posts_processed.csv
│
├── logs/
│
├── src/
│   ├── api_client.py
│   ├── config.py
│   ├── data_loader.py
│   ├── load_data.py
│   ├── pipeline.py
│   ├── transformer.py
│   └── validator.py
│
├── tests/
│   ├── test_api_client.py
│   ├── test_data_loader.py
│   ├── test_pipeline.py
│   ├── test_transformer.py
│   └── test_validator.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```


## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/production-api-data-pipeline.git
cd production-api-data-pipeline
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows:**

```cmd
.venv\Scripts\activate
```

** macOS / Linux:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root directory with the following configuration:

```env
API_URL=https://jsonplaceholder.typicode.com/posts
API_TIMEOUT=15
```

The `.env` file stores environment-specific configuration and is excluded from version control.

### 6. Run the pipeline

From the project root directory, execute:

```bash
python -m src.pipeline
```

The pipeline retrieves the API records, saves the raw JSON data, transforms and validates the records, and exports the processed data to CSV.



## Testing

The project uses Pytest to perform automated unit and integration testing.

### Run all tests

From the project root directory, execute:

```bash
python -m pytest -v
```

### Test coverage

The test suite currently contains 19 automated tests across five test modules.

| Test Module | Coverage |
|---|---|
| `test_api_client.py` | API success, HTTP errors and request timeouts |
| `test_data_loader.py` | Successful loading, missing files and invalid JSON |
| `test_transformer.py` | DataFrame creation, title length calculation, record count and empty input |
| `test_validator.py` | Missing values, duplicate records, duplicate IDs and empty datasets |
| `test_pipeline.py` | Successful execution, API failure, validation failure and empty API responses |

All 19 tests currently pass.

## Future Improvements

Potential enhancements include:

- Integrating additional API data sources.
- Implementing automated scheduling.
- Adding database storage.
- Introducing data transformation and aggregation for analytical reporting.
- Containerizing the pipeline using Docker.
- Deploying the pipeline to a cloud environment.
