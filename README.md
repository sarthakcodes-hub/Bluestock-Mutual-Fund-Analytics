# 📊 Mutual Fund Analytics Platform

An end-to-end **Data Engineering & Data Analytics Capstone Project** focused on building a Mutual Fund Analytics Platform using real-world financial datasets. This project involves data ingestion, ETL pipeline development, SQL database design, exploratory data analysis (EDA), performance analytics, and interactive dashboard creation.

---

## 📌 Project Overview

The objective of this project is to design and implement a complete analytics pipeline for mutual fund data. It integrates multiple datasets, fetches live Net Asset Value (NAV) data from public APIs, performs data validation and transformation, stores cleaned data in a relational database, and presents actionable insights through interactive dashboards.

This project simulates a real-world fintech data engineering workflow.

---

## 🎯 Objectives

- Build an ETL pipeline for mutual fund datasets.
- Fetch live NAV data using the MFAPI REST API.
- Validate and clean financial datasets.
- Design and implement a relational SQLite database.
- Perform Exploratory Data Analysis (EDA).
- Calculate fund performance and risk metrics.
- Build an interactive Power BI/Tableau dashboard.
- Document the complete analytics workflow.

---

## 🛠️ Tech Stack

### Programming
- Python 3.x

### Libraries
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Requests
- SQLAlchemy
- SciPy
- Jupyter Notebook

### Database
- SQLite

### Visualization
- Power BI / Tableau

### Version Control
- Git
- GitHub

---

## 📂 Project Structure

```text
MutualFundAnalytics/
│
├── data/
│   ├── raw/
│   └── processed/
│       └── clean_nav_history.csv
│       ├── clean_investor_transactions.csv
│       └── clean_scheme_performance.csv
├── notebooks/
│   └── EDA_Analysis.ipynb
├── scripts/
│   ├── data_ingestion.py
│   ├── live_nav_fetch.py
│   ├── clean_nav_history.py
│   ├── clean_transactions.py
│   ├── clean_scheme_performance.py
│   └── load_to_sqlite.py
│
├── sql/
│   ├── schema.sql
│   └── queries.sql
│
├── dashboard/
│
├── reports/
│
├── bluestock_mf.db
├── data_dictionary.md
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Datasets

The project uses 10 provided datasets covering various aspects of the Indian Mutual Fund industry.

| Dataset | Description |
|----------|-------------|
| 01_fund_master | Master information for mutual fund schemes |
| 02_nav_history | Historical daily NAV values |
| 03_aum_by_fund_house | Quarterly Assets Under Management |
| 04_monthly_sip_inflows | Monthly SIP statistics |
| 05_category_inflows | Category-wise net inflows |
| 06_industry_folio_count | Mutual fund folio counts |
| 07_scheme_performance | Fund performance metrics |
| 08_investor_transactions | Investor transaction records |
| 09_portfolio_holdings | Portfolio holdings |
| 10_benchmark_indices | Market benchmark indices |

---

## 🌐 Live API Integration

Historical NAV data is fetched using the public MFAPI endpoint.

Example:

```
GET https://api.mfapi.in/mf/{scheme_code}
```

Sample Scheme Codes:

- 125497
- 119551
- 120503
- 118632
- 119092
- 120841

The API response is parsed and stored as CSV files for further analysis.

---

## ✅ Day 1 Progress

- [x] Project Setup
- [x] Git Repository Initialized
- [x] Virtual Environment Created
- [x] Dependencies Installed
- [x] Loaded all 10 CSV datasets
- [x] Performed initial data exploration
- [x] Fetched live NAV data using MFAPI
- [x] Downloaded NAV history for selected schemes
- [x] Explored fund master dataset
- [x] Validated AMFI codes
- [x] Generated initial data quality summary

## ✅ Day 2 – Data Cleaning & Database
- [x] Cleaned NAV history dataset
- [x] Cleaned investor transactions dataset
- [x] Cleaned scheme performance dataset
- [x] Validated expense ratios, transaction types, KYC status, and NAV values
- [x] Designed SQLite Star Schema
- [x] Created relational database (bluestock_mf.db)
- [x] Loaded cleaned datasets into SQLite using SQLAlchemy
- [x] Verified database row counts
- [x] Wrote 10 analytical SQL queries
- [x] Created comprehensive data dictionary

## ✅ Day 3 – Exploratory Data Analysis
- [x] Performed daily NAV trend analysis for all 40 mutual fund schemes
- [x] Visualized 2023 bull-run and 2024 market-correction periods
- [x] Analyzed annual AUM growth by fund house from 2022–2025
- [x] Analyzed monthly SIP inflow trends from 2022–2025
- [x] Created category-wise monthly inflow heatmap
- [x] Analyzed investor demographics by age group and gender
- [x] Analyzed SIP investment amounts across different age groups
- [x] Analyzed geographic SIP distribution by state
- [x] Compared SIP investment distribution between T30 and B30 cities
- [x] Analyzed mutual fund folio growth from 2022–2025
- [x] Computed daily NAV return correlations for 10 selected schemes
- [x] Analyzed aggregate sector allocation across mutual fund portfolios
- [x] Created 15+ EDA visualizations using Plotly, Seaborn, and Matplotlib
- [x] Documented 10 key business insights from the exploratory analysis
- [x] Exported charts as PNG/HTML files for the final report
- [x] Completed EDA_Analysis.ipynb for exploratory analysis and visualization

## ✅ Day 4 – Performance Analytics
- [x] Computed daily NAV returns for all 40 mutual fund schemes
- [x] Calculated 1-year, 3-year, and 5-year CAGR for fund performance comparison
- [x] Calculated and ranked Sharpe Ratios using a 6.5% risk-free rate proxy
- [x] Calculated and analyzed Sortino Ratios using downside return volatility
- [x] Computed Alpha and Beta using OLS regression against the Nifty 100 benchmark
- [x] Calculated Maximum Drawdown and identified peak-to-trough decline periods
- [x] Developed a composite Fund Scorecard using return, risk, alpha, expense ratio, and drawdown rankings
- [x] Ranked all 40 mutual fund schemes using a 0–100 composite scoring methodology
- [x] Selected the top 5 funds based on the composite Fund Score
- [x] Compared top-performing funds against Nifty 50 and Nifty 100 over a 3-year period
- [x] Calculated annualized Tracking Error against Nifty 50 and Nifty 100
- [x] Created benchmark comparison visualization for the top 5 funds
- [x] Exported performance analytics results and benchmark comparison charts
- [x] Generated fund_scorecard.csv and tracking_error.csv
- [x] Completed Performance_Analytics.ipynb covering fund performance, risk, and benchmark analysis
---

## 📈 Project Workflow

```
Raw CSV Files
       │
       ▼
Data Ingestion
       │
       ▼
Data Validation
       │
       ▼
Data Cleaning
       │
       ▼
Processed CSV Files
       │
       ▼
SQLite Database
       │
       ▼
Analytical SQL Queries
       │
       ▼
Exploratory Data Analysis
       │
       ▼
Interactive Dashboard
```

---

## 📜 License

This project is created for educational and learning purposes as part of a Data Engineering & Data Analytics Capstone Project.

---

## 👨‍💻 Author

**Sarthak Chakraborty**

Data Analytics | Data Engineering | Python | SQL | Power BI
