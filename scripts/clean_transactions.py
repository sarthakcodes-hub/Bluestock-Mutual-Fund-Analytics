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
    "08_investor_transactions.csv"
)

PROCESSED_FILE = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "clean_investor_transactions.csv"
)

# Create processed folder if it doesn't exist
os.makedirs(os.path.dirname(PROCESSED_FILE), exist_ok=True)

# ----------------------------------------------------
# Load Dataset
# ----------------------------------------------------
print("=" * 80)
print("LOADING INVESTOR TRANSACTIONS")
print("=" * 80)

df = pd.read_csv(RAW_FILE)

print(f"\nOriginal Shape : {df.shape}")

# ----------------------------------------------------
# Convert Date
# ----------------------------------------------------
print("\nConverting transaction_date to datetime...")

df["transaction_date"] = pd.to_datetime(df["transaction_date"])

# ----------------------------------------------------
# Remove Duplicates
# ----------------------------------------------------
duplicates = df.duplicated().sum()

print(f"Duplicate Rows Found : {duplicates}")

df = df.drop_duplicates()

# ----------------------------------------------------
# Standardize Transaction Types
# ----------------------------------------------------
print("\nStandardizing transaction types...")

df["transaction_type"] = (
    df["transaction_type"]
      .str.strip()
      .str.title()
)

valid_transactions = [
    "Sip",
    "Lumpsum",
    "Redemption"
]

invalid_transaction = (
    ~df["transaction_type"].isin(valid_transactions)
).sum()

print(f"Invalid Transaction Types : {invalid_transaction}")

# ----------------------------------------------------
# Validate Amount
# ----------------------------------------------------
invalid_amount = (df["amount_inr"] <= 0).sum()

print(f"Invalid Amount Records : {invalid_amount}")

# ----------------------------------------------------
# Validate KYC Status
# ----------------------------------------------------
valid_kyc = [
    "Verified",
    "Pending"
]

invalid_kyc = (
    ~df["kyc_status"].isin(valid_kyc)
).sum()

print(f"Invalid KYC Status : {invalid_kyc}")

# ----------------------------------------------------
# Final Shape
# ----------------------------------------------------
print(f"\nFinal Shape : {df.shape}")

# ----------------------------------------------------
# Save
# ----------------------------------------------------
df.to_csv(
    PROCESSED_FILE,
    index=False
)

print("\nClean dataset saved successfully.")

print(PROCESSED_FILE)