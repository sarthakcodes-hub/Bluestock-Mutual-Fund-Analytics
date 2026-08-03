import os
import pandas as pd
from sqlalchemy import create_engine

# ----------------------------------------------------
# Project Paths
# ----------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PROCESSED_PATH = os.path.join(BASE_DIR, "data", "processed")

DATABASE_PATH = os.path.join(
    BASE_DIR,
    "bluestock_mf.db"
)

# ----------------------------------------------------
# Create SQLite Engine
# ----------------------------------------------------
print("=" * 80)
print("CREATING SQLITE DATABASE")
print("=" * 80)

engine = create_engine(
    f"sqlite:///{DATABASE_PATH}"
)

print(f"\nDatabase Created:\n{DATABASE_PATH}")

# ----------------------------------------------------
# Files to Load
# ----------------------------------------------------
datasets = {

    "dim_fund":
        "01_fund_master.csv",

    "fact_nav":
        "clean_nav_history.csv",

    "fact_transactions":
        "clean_investor_transactions.csv",

    "fact_performance":
        "clean_scheme_performance.csv",

    "fact_aum":
        "03_aum_by_fund_house.csv",
        
    "monthly_sip_inflows": "04_monthly_sip_inflows.csv",
    "category_inflows": "05_category_inflows.csv",
    "industry_folio_count": "06_industry_folio_count.csv",
    "portfolio_holdings": "09_portfolio_holdings.csv",
    "benchmark_indices": "10_benchmark_indices.csv"
}

# ----------------------------------------------------
# Load Each Dataset
# ----------------------------------------------------
print("\nLoading Tables...\n")

for table_name, file_name in datasets.items():

    # Decide whether file is in raw or processed
    if file_name.startswith("clean_"):
        file_path = os.path.join(PROCESSED_PATH, file_name)
    else:
        file_path = os.path.join(BASE_DIR, "data", "raw", file_name)

    df = pd.read_csv(file_path)

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    print(f"{table_name:<20} Loaded ({len(df)} rows)")

print("\nAll tables loaded successfully.")

# ----------------------------------------------------
# Verify Row Counts
# ----------------------------------------------------
print("\n" + "=" * 80)
print("VERIFYING TABLE ROW COUNTS")
print("=" * 80)

for table_name in datasets.keys():

    query = f"SELECT COUNT(*) AS total FROM {table_name}"

    count = pd.read_sql(query, engine)

    print(f"{table_name:<20} {count.iloc[0,0]} rows")