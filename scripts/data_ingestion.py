import os
import pandas as pd

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "raw")

print("=" * 80)
print("MUTUAL FUND DATA INGESTION")
print("=" * 80)

# -----------------------------
# Get all CSV files
# -----------------------------
csv_files = sorted(
    [file for file in os.listdir(RAW_DATA_PATH) if file.endswith(".csv")]
)

print(f"\nFound {len(csv_files)} CSV files.\n")

# -----------------------------
# Load and inspect each dataset
# -----------------------------
for file in csv_files:

    file_path = os.path.join(RAW_DATA_PATH, file)

    print("=" * 80)
    print(f"Dataset : {file}")

    try:
        df = pd.read_csv(file_path)

        print(f"\nShape : {df.shape}")

        print("\nColumns:")
        print(df.columns.tolist())

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())

        print("\nMissing Values:")
        print(df.isnull().sum())

        print("\nDuplicate Rows:")
        print(df.duplicated().sum())

        print("\nMemory Usage:")
        print(f"{df.memory_usage(deep=True).sum()/1024:.2f} KB")

    except Exception as e:
        print(f"\nError reading {file}")
        print(e)

    print("=" * 80)
    print()

