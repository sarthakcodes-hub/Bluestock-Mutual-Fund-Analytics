import os
import pandas as pd

# ----------------------------------------------------
# Project Paths
# ----------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_FILE = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "02_nav_history.csv"
)

PROCESSED_FILE = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "clean_nav_history.csv"
)

# ----------------------------------------------------
# Load Dataset
# ----------------------------------------------------
print("=" * 80)
print("LOADING NAV HISTORY DATASET")
print("=" * 80)

df = pd.read_csv(RAW_FILE)

print(f"\nOriginal Shape : {df.shape}")

# ----------------------------------------------------
# Convert Date
# ----------------------------------------------------
print("\nConverting date column to datetime...")

df["date"] = pd.to_datetime(df["date"])

# ----------------------------------------------------
# Sort
# ----------------------------------------------------
print("Sorting by amfi_code and date...")

df = df.sort_values(
    by=["amfi_code", "date"]
)

# ----------------------------------------------------
# Remove Duplicate Records
# ----------------------------------------------------
duplicates = df.duplicated().sum()

print(f"Duplicate Rows Found : {duplicates}")

df = df.drop_duplicates()

# ----------------------------------------------------
# Validate NAV
# ----------------------------------------------------
invalid_nav = (df["nav"] <= 0).sum()

print(f"Invalid NAV Values : {invalid_nav}")

# ----------------------------------------------------
# Forward Fill Missing NAV
# ----------------------------------------------------
missing_before = df["nav"].isnull().sum()

print(f"Missing NAV Before Fill : {missing_before}")

df["nav"] = (
    df.groupby("amfi_code")["nav"]
      .ffill()
)

missing_after = df["nav"].isnull().sum()

print(f"Missing NAV After Fill : {missing_after}")

# ----------------------------------------------------
# Final Shape
# ----------------------------------------------------
print(f"\nFinal Shape : {df.shape}")

# ----------------------------------------------------
# Save Clean Dataset
# ----------------------------------------------------
df.to_csv(
    PROCESSED_FILE,
    index=False
)

print("\nClean dataset saved successfully.")

print(PROCESSED_FILE)