import pandas as pd  # Import pandas library for working with data tables


# Function to validate cleaned data and generate a report
def validate_data(file_path, report_path):

    # Load the cleaned dataset from CSV
    df = pd.read_csv(file_path)

    # Create a list to store validation results
    report_lines = []

    # Add report title
    report_lines.append("WAREHOUSE DATA VALIDATION REPORT")

    # Add a separator line
    report_lines.append("=" * 40)

    # -------------------------------
    # Check 1: Row count
    # -------------------------------
    # Count total number of rows in dataset
    report_lines.append(f"Total rows: {len(df)}")

    # -------------------------------
    # Check 2: Missing machine_id
    # -------------------------------
    # Count how many machine_id values are missing
    missing_machine_id = df["machine_id"].isna().sum()
    report_lines.append(f"Missing machine_id values: {missing_machine_id}")

    # -------------------------------
    # Check 3: Missing item_id
    # -------------------------------
    # Count how many item_id values are missing
    missing_item_id = df["item_id"].isna().sum()
    report_lines.append(f"Missing item_id values: {missing_item_id}")

    # -------------------------------
    # Check 4: Invalid timestamps
    # -------------------------------
    # Count timestamps that failed conversion (NaT values)
    invalid_timestamps = df["timestamp"].isna().sum()
    report_lines.append(f"Invalid timestamps: {invalid_timestamps}")

    # -------------------------------
    # Check 5: Invalid event types
    # -------------------------------
    # Count rows where event_type is marked as invalid_event
    invalid_event_types = (df["event_type"] == "invalid_event").sum()
    report_lines.append(f"Invalid event types: {invalid_event_types}")

    # -------------------------------
    # Check 6: Duplicate rows
    # -------------------------------
    # Count duplicate rows in dataset
    duplicate_rows = df.duplicated().sum()
    report_lines.append(f"Duplicate rows: {duplicate_rows}")

    # -------------------------------
    # Check 7: Missing status
    # -------------------------------
    # Count missing status values
    missing_status = df["status"].isna().sum()
    report_lines.append(f"Missing status values: {missing_status}")

    # -------------------------------
    # Save report to file
    # -------------------------------
    # Open report file in write mode
    with open(report_path, "w") as file:
        # Write each line into the report file
        for line in report_lines:
            file.write(line + "\n")

    # -------------------------------
    # Print results to terminal
    # -------------------------------
    print("\nValidation completed.")
    print(f"Validation report saved to {report_path}")

    # Print full report in terminal
    for line in report_lines:
        print(line)


# Main function to run validation process
def main():

    # Path to cleaned data
    input_file = "data/processed/warehouse_events_clean.csv"

    # Path where validation report will be saved
    report_file = "reports/validation_report.txt"

    # Run validation function
    validate_data(input_file, report_file)


# Run the script only if executed directly
if __name__ == "__main__":
    main()