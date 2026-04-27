import pandas as pd  # Import pandas library (used for working with data tables)


def load_data(file_path):  # Function to load data from a CSV file
    return pd.read_csv(file_path)  # Read CSV file and return it as a DataFrame (table)


def remove_duplicates(df):  # Function to remove duplicate rows
    return df.drop_duplicates()  # Drops duplicate rows and returns cleaned DataFrame


def clean_text_columns(df):  # Function to clean text-based columns
    # Remove extra spaces and convert event_type to lowercase
    df["event_type"] = df["event_type"].str.strip().str.lower()
    
    # Fill missing location values with "unknown" and remove extra spaces
    df["location"] = df["location"].fillna("unknown").str.strip()
    
    # Fill missing status with "unknown", remove spaces, and convert to lowercase
    df["status"] = df["status"].fillna("unknown").str.strip().str.lower()
    
    return df  # Return cleaned DataFrame


def clean_machine_id(df):  # Function to clean machine_id column
    # Replace missing machine_id values with a placeholder
    df["machine_id"] = df["machine_id"].fillna("unknown_machine")
    return df


def clean_item_id(df):  # Function to clean item_id column
    # Replace missing item_id values with a placeholder
    df["item_id"] = df["item_id"].fillna("unknown_item")
    return df


def clean_timestamps(df):  # Function to clean timestamp column
    # Convert timestamp to datetime format
    # If conversion fails, set value to NaT (Not a Time)
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    return df


def filter_event_types(df):  # Function to validate event types
    # Define list of allowed/valid event types
    valid_event_types = ["pickup", "dropoff", "scan", "move", "error"]
    
    # If event_type is not in valid list, replace it with "invalid_event"
    df["event_type"] = df["event_type"].where(
        df["event_type"].isin(valid_event_types), 
        "invalid_event"
    )
    
    return df


def save_data(df, output_path):  # Function to save cleaned data
    # Save DataFrame to CSV file without row index
    df.to_csv(output_path, index=False)


def main():  # Main function to run the full ETL pipeline
    
    # Define input (raw data) and output (clean data) file paths
    input_file = "data/raw/warehouse_events_raw.csv"
    output_file = "data/processed/warehouse_events_clean.csv"

    # Step 1: Load raw data
    df = load_data(input_file)

    # Print raw data to see original dataset
    print("Raw warehouse data:")
    print(df)

    # Step 2: Apply transformations (cleaning steps)
    df = remove_duplicates(df)       # Remove duplicate rows
    df = clean_text_columns(df)      # Clean text fields
    df = clean_machine_id(df)        # Fix missing machine IDs
    df = clean_item_id(df)           # Fix missing item IDs
    df = clean_timestamps(df)        # Convert timestamps
    df = filter_event_types(df)      # Validate event types

    # Step 3: Save cleaned data
    save_data(df, output_file)

    # Print cleaned data
    print("\nCleaned warehouse data:")
    print(df)
    
    # Print confirmation message
    print(f"\nCleaned file saved to {output_file}")


# This ensures the script runs only when executed directly (not when imported)
if __name__ == "__main__":
    main()