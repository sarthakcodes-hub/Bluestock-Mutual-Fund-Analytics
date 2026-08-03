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
    "07_scheme_performance.csv"
)

PROCESSED_FILE = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "clean_scheme_performance.csv"
)

os.makedirs(os.path.dirname(PROCESSED_FILE), exist_ok=True)

# ----------------------------------------------------
# Load Dataset
# ----------------------------------------------------
print("=" * 80)
print("LOADING SCHEME PERFORMANCE DATA")
print("=" * 80)

df = pd.read_csv(RAW_FILE)

print(f"\nOriginal Shape : {df.shape}")

# ----------------------------------------------------
# Remove Duplicates
# ----------------------------------------------------
duplicates = df.duplicated().sum()

print(f"\nDuplicate Rows Found : {duplicates}")

df = df.drop_duplicates()

# ----------------------------------------------------
# Columns that should be numeric
# ----------------------------------------------------
numeric_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct"
]

print("\nChecking numeric columns...")

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# ----------------------------------------------------
# Missing Numeric Values
# ----------------------------------------------------
print("\nMissing Values in Numeric Columns:")

print(df[numeric_columns].isnull().sum())

# ----------------------------------------------------
# Expense Ratio Validation
# ----------------------------------------------------
invalid_expense = (
    (df["expense_ratio_pct"] < 0.1) |
    (df["expense_ratio_pct"] > 2.5)
).sum()

print(f"\nExpense Ratio Outside 0.1% - 2.5% : {invalid_expense}")

# ----------------------------------------------------
# Morningstar Rating Validation
# ----------------------------------------------------
invalid_rating = (
    (df["morningstar_rating"] < 1) |
    (df["morningstar_rating"] > 5)
).sum()

print(f"Invalid Morningstar Ratings : {invalid_rating}")

# ----------------------------------------------------
# Flag Return Anomalies
# ----------------------------------------------------
print("\nChecking Return Values...")

return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

for column in return_columns:

    negative_returns = (df[column] < -100).sum()

    extreme_returns = (df[column] > 200).sum()

    print(f"\n{column}")

    print(f"Returns < -100% : {negative_returns}")

    print(f"Returns > 200% : {extreme_returns}")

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