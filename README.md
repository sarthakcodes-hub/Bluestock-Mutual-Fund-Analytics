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
│
├── notebooks/
│
├── scripts/
│   ├── data_ingestion.py
│   └── live_nav_fetch.py
│
├── sql/
│
├── dashboard/
│
├── reports/
│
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
```

---

## 📜 License

This project is created for educational and learning purposes as part of a Data Engineering & Data Analytics Capstone Project.

---

## 👨‍💻 Author

**Sarthak Chakraborty**

Data Analytics | Data Engineering | Python | SQL | Power BI