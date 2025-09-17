import os
import pandas as pd

# Path to your data folder
DATA_FOLDER = r"MachineLearningCSV/MachineLearningCSV/MachineLearningCVE"

# List all CSV files in the folder
csv_files = [f for f in os.listdir(DATA_FOLDER) if f.endswith('.csv')]

for csv_file in csv_files:
    file_path = os.path.join(DATA_FOLDER, csv_file)
    print(f"\n=== {csv_file} ===")
    try:
        # Read only the first 5 rows to avoid memory issues
        df = pd.read_csv(file_path, nrows=5)
        print("Columns:", list(df.columns))
        print("Sample data:")
        print(df.head())
        print("Data types:")
        print(df.dtypes)
    except Exception as e:
        print(f"Could not read {csv_file}: {e}") 