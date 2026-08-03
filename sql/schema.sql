-- =====================================================
-- Drop Tables if they already exist
-- =====================================================

DROP TABLE IF EXISTS fact_nav;
DROP TABLE IF EXISTS fact_transactions;
DROP TABLE IF EXISTS fact_performance;
DROP TABLE IF EXISTS fact_aum;

DROP TABLE IF EXISTS dim_date;
DROP TABLE IF EXISTS dim_fund;

-- =====================================================
-- Dimension Table: Fund
-- =====================================================

CREATE TABLE dim_fund (

    amfi_code INTEGER PRIMARY KEY,

    fund_house TEXT,

    scheme_name TEXT,

    category TEXT,

    sub_category TEXT,

    plan TEXT,

    fund_manager TEXT,

    expense_ratio_pct REAL,

    risk_category TEXT

);

-- =====================================================
-- Dimension Table: Date
-- =====================================================

CREATE TABLE dim_date (

    date_id INTEGER PRIMARY KEY AUTOINCREMENT,

    date DATE UNIQUE,

    year INTEGER,

    quarter INTEGER,

    month INTEGER,

    day INTEGER

);

-- =====================================================
-- Fact Table: NAV
-- =====================================================

CREATE TABLE fact_nav (

    nav_id INTEGER PRIMARY KEY AUTOINCREMENT,

    amfi_code INTEGER,

    date DATE,

    nav REAL,

    FOREIGN KEY (amfi_code)

        REFERENCES dim_fund(amfi_code)

);

-- =====================================================
-- Fact Table: Transactions
-- =====================================================

CREATE TABLE fact_transactions (

    transaction_id TEXT PRIMARY KEY,

    investor_id TEXT,

    amfi_code INTEGER,

    transaction_date DATE,

    transaction_type TEXT,

    amount_inr REAL,

    state TEXT,

    city TEXT,

    city_tier TEXT,

    age_group TEXT,

    gender TEXT,

    annual_income_lakh REAL,

    payment_mode TEXT,

    kyc_status TEXT,

    FOREIGN KEY (amfi_code)

        REFERENCES dim_fund(amfi_code)

);

-- =====================================================
-- Fact Table: Performance
-- =====================================================

CREATE TABLE fact_performance (

    amfi_code INTEGER PRIMARY KEY,

    return_1yr_pct REAL,

    return_3yr_pct REAL,

    return_5yr_pct REAL,

    benchmark_3yr_pct REAL,

    alpha REAL,

    beta REAL,

    sharpe_ratio REAL,

    sortino_ratio REAL,

    std_dev_ann_pct REAL,

    max_drawdown_pct REAL,

    aum_crore REAL,

    morningstar_rating INTEGER,

    FOREIGN KEY (amfi_code)

        REFERENCES dim_fund(amfi_code)

);

-- =====================================================
-- Fact Table: AUM
-- =====================================================

CREATE TABLE fact_aum (

    aum_id INTEGER PRIMARY KEY AUTOINCREMENT,

    fund_house TEXT,

    date DATE,

    aum_lakh_crore REAL,

    aum_crore REAL,

    num_schemes INTEGER

);