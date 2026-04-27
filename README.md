# Warehouse ETL Validation Pipeline

A warehouse-style data engineering project that simulates an end-to-end ETL pipeline, runs automated validation checks, and displays results in a Streamlit dashboard.

## Project Overview

This project is designed to reflect warehouse automation data engineering work. It processes raw warehouse event data, cleans and standardizes it, validates the processed output, and presents the results in a simple dashboard.

## Features

- Reads raw warehouse event data from CSV
- Removes duplicate rows
- Cleans text fields and missing values
- Standardizes event types
- Converts timestamps into usable datetime values
- Saves processed data to a clean CSV
- Runs automated validation checks
- Generates a validation report
- Displays metrics and charts in a Streamlit dashboard

## Project Structure

warehouse-etl-validation-pipeline/
├── data/
│   ├── raw/
│   │   └── warehouse_events_raw.csv
│   └── processed/
│       └── warehouse_events_clean.csv
├── reports/
│   └── validation_report.txt
├── scripts/
│   ├── etl_pipeline.py
│   └── validate_data.py
├── dashboard.py
├── README.md
├── requirements.txt
└── .gitignore

## Tools Used

- Python
- Pandas
- Streamlit

## Workflow

1. Extract raw warehouse event data
2. Transform and clean the dataset
3. Load the cleaned data into a processed CSV
4. Validate the processed data
5. Display the results in a dashboard

## How to Run

Install dependencies:

```bash
pip3 install -r requirements.txt
