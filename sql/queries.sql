-- Query 1: Top 5 Funds by AUM
-- Business Question: Which funds have the highest Assets Under Management (AUM)?
SELECT
    scheme_name,
    fund_house,
    aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;


-- Query 2: Average NAV Per Month
-- Business Question: What is the average NAV for each month?
SELECT
    strftime('%Y-%m', date) AS month,
    ROUND(AVG(nav), 2) AS average_nav
FROM fact_nav
GROUP BY month
ORDER BY month;

-- Query 3: Year-over-Year SIP Growth
-- Business Question: How has SIP inflow changed over time?
SELECT
    month,
    sip_inflow_crore,
    yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY month;

-- Query 4: Transactions by State
-- Business Question: Which states contribute the highest transaction amount?
SELECT
    state,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;

-- Query 5: Funds with Expense Ratio Less Than 1%
SELECT
    scheme_name,
    fund_house,
    expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct;

-- Query 6: Average Return by Category
SELECT
    category,
    ROUND(AVG(return_3yr_pct),2) AS avg_return
FROM fact_performance
GROUP BY category
ORDER BY avg_return DESC;

-- Query 7: Highest Sharpe Ratio
SELECT
    scheme_name,
    sharpe_ratio
FROM fact_performance
ORDER BY sharpe_ratio DESC
LIMIT 10;

-- Query 8: Total Transactions by Type
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY transaction_type;

-- Query 9: Average Annual Income by Age Group
SELECT
    age_group,
    ROUND(AVG(annual_income_lakh),2) AS average_income
FROM fact_transactions
GROUP BY age_group
ORDER BY average_income DESC;

-- Query 10: Top Fund Houses by Number of Schemes
SELECT
    fund_house,
    COUNT(*) AS total_schemes
FROM dim_fund
GROUP BY fund_house
ORDER BY total_schemes DESC;