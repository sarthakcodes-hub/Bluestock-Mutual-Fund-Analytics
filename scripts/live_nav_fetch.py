import os
import re
import requests
import pandas as pd

# --------------------------------------------------
# Project Paths
# --------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "raw")

# --------------------------------------------------
# AMFI Scheme Codes
# --------------------------------------------------
schemes = {
    125497: "hdfc_top100",
    119551: "sbi_bluechip",
    120503: "icici_bluechip",
    118632: "nippon_largecap",
    119092: "axis_bluechip",
    120841: "kotak_bluechip"
}

print("=" * 80)
print("LIVE NAV DATA DOWNLOAD")
print("=" * 80)

for code, filename in schemes.items():

    print(f"\nFetching Scheme Code: {code}")

    url = f"https://api.mfapi.in/mf/{code}"

    try:

        response = requests.get(url, timeout=15)
        response.raise_for_status()

        json_data = response.json()

        meta = json_data["meta"]

        print(f"Scheme Name : {meta['scheme_name']}")
        print(f"Fund House  : {meta['fund_house']}")

        nav_df = pd.DataFrame(json_data["data"])

        output_path = os.path.join(
            RAW_DATA_PATH,
            f"{filename}.csv"
        )

        nav_df.to_csv(output_path, index=False)

        print(f"Saved -> {filename}.csv")

    except Exception as e:
        print(f"Failed for {code}")
        print(e)

print("\n" + "=" * 80)
print("NAV DOWNLOAD COMPLETED")
print("=" * 80)
