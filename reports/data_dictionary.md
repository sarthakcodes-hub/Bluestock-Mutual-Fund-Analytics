 # Data Dictionary

Last updated: 2026-08-03

This document describes the tables and columns ingested into the project's SQLite database. For each table we list column names, types, and a short description, plus the original CSV source.

---

## dim_fund

Description: Master list of mutual fund schemes.

| Column | Type | Description |
|---|---|---|
| amfi_code | INTEGER | Unique AMFI identifier (Primary Key) |
| fund_house | TEXT | Asset Management Company (AMC) |
| scheme_name | TEXT | Scheme name |
| category | TEXT | Broad fund category (Equity, Debt, Hybrid, etc.) |
| sub_category | TEXT | Specific fund classification |
| plan | TEXT | Regular / Direct |
| launch_date | DATE | Scheme launch date |
| benchmark | TEXT | Benchmark index |
| expense_ratio_pct | REAL | Expense ratio (%) |
| exit_load_pct | REAL | Exit load (%) |
| min_sip_amount | INTEGER | Minimum SIP amount |
| min_lumpsum_amount | INTEGER | Minimum lump sum amount |
| fund_manager | TEXT | Fund manager name |
| risk_category | TEXT | Risk classification |
| sebi_category_code | TEXT | SEBI category identifier |

Source: 01_fund_master.csv

---

## fact_nav

Description: Historical daily NAV for every scheme.

| Column | Type | Description |
|---|---|---|
| amfi_code | INTEGER | Scheme identifier |
| date | DATE | NAV date |
| nav | REAL | Net Asset Value |

Source: 02_nav_history.csv

---

## fact_transactions

Description: Investor transaction history (SIP, Lumpsum, Redemption).

| Column | Type | Description |
|---|---|---|
| investor_id | TEXT | Investor identifier |
| transaction_date | DATE | Transaction date |
| amfi_code | INTEGER | Scheme identifier |
| transaction_type | TEXT | SIP / Lumpsum / Redemption |
| amount_inr | REAL | Transaction amount (INR) |
| state | TEXT | Investor state |
| city | TEXT | Investor city |
| city_tier | TEXT | T30 / B30 classification |
| age_group | TEXT | Age bracket |
| gender | TEXT | Gender |
| annual_income_lakh | REAL | Annual income (lakh INR) |
| payment_mode | TEXT | UPI / Cheque / Net Banking etc. |
| kyc_status | TEXT | KYC status |

Source: 08_investor_transactions.csv

---

## fact_performance

Description: Scheme-level performance metrics and risk measures.

| Column | Type | Description |
|---|---|---|
| amfi_code | INTEGER | Scheme identifier (PK) |
| return_1yr_pct | REAL | 1-year return (%) |
| return_3yr_pct | REAL | 3-year return (%) |
| return_5yr_pct | REAL | 5-year return (%) |
| benchmark_3yr_pct | REAL | Benchmark 3-year return (%) |
| alpha | REAL | Alpha |
| beta | REAL | Beta |
| sharpe_ratio | REAL | Sharpe ratio |
| sortino_ratio | REAL | Sortino ratio |
| std_dev_ann_pct | REAL | Annualized standard deviation (%) |
| max_drawdown_pct | REAL | Maximum drawdown (%) |
| aum_crore | REAL | Assets Under Management (crore) |
| expense_ratio_pct | REAL | Expense ratio (%) |
| morningstar_rating | INTEGER | Morningstar rating (1–5) |

Source: 07_scheme_performance.csv

---

## fact_aum

Description: Quarterly AUM by fund house.

| Column | Type | Description |
|---|---|---|
| date | DATE | Reporting quarter |
| fund_house | TEXT | Asset Management Company |
| aum_lakh_crore | REAL | AUM (lakh crore) |
| aum_crore | REAL | AUM (crore) |
| num_schemes | INTEGER | Number of schemes |

Source: 03_aum_by_fund_house.csv

---

## monthly_sip_inflows

Description: Industry SIP inflows and growth metrics.

| Column | Type | Description |
|---|---|---|
| month | DATE | Reporting month |
| sip_inflow_crore | REAL | Monthly SIP inflow (crore) |
| active_sip_accounts_crore | REAL | Active SIP accounts (crore) |
| new_sip_accounts_lakh | REAL | New SIP accounts (lakh) |
| sip_aum_lakh_crore | REAL | SIP AUM (lakh crore) |
| yoy_growth_pct | REAL | YoY growth (%) |

Source: 04_monthly_sip_inflows.csv

---

## category_inflows

Description: Net inflows by mutual fund category.

| Column | Type | Description |
|---|---|---|
| month | DATE | Month |
| category | TEXT | Fund category |
| net_inflow_crore | REAL | Net inflow (crore) |

Source: 05_category_inflows.csv

---

## industry_folio_count

Description: Industry folio counts (equity, debt, hybrid, etc.).

| Column | Type | Description |
|---|---|---|
| month | DATE | Month |
| total_folios_crore | REAL | Total folios (crore) |
| equity_folios_crore | REAL | Equity folios (crore) |
| debt_folios_crore | REAL | Debt folios (crore) |
| hybrid_folios_crore | REAL | Hybrid folios (crore) |
| others_folios_crore | REAL | Other folios (crore) |

Source: 06_industry_folio_count.csv

---

## portfolio_holdings

Description: Holdings for each scheme (latest portfolio snapshots).

| Column | Type | Description |
|---|---|---|
| amfi_code | INTEGER | Scheme identifier |
| stock_symbol | TEXT | NSE symbol |
| stock_name | TEXT | Company name |
| sector | TEXT | Business sector |
| weight_pct | REAL | Allocation (%) |
| market_value_cr | REAL | Market value (crore) |
| current_price_inr | REAL | Current price (INR) |
| portfolio_date | DATE | Portfolio date |

Source: 09_portfolio_holdings.csv

---

## benchmark_indices

Description: Daily values for benchmark indices used in analysis.

| Column | Type | Description |
|---|---|---|
| date | DATE | Trading date |
| index_name | TEXT | Index name |
| close_value | REAL | Closing index value |

Source: 10_benchmark_indices.csv

---

## Project Summary

The Mutual Fund Analytics Platform ingests multiple public datasets and live NAVs into a centralized SQLite database. Data is validated, cleaned, and transformed before usage in SQL analytics, EDA, and dashboards. This data dictionary is the canonical reference for table structures and original sources.

If you want, I can:

- export this document to PDF
- add example queries for each table
- link each table to sample CSV rows