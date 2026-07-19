-- ==========================================================
-- DATASET
-- ==========================================================

CREATE SCHEMA IF NOT EXISTS financial_trade;

-- ==========================================================
-- FACT TABLE
-- ==========================================================

CREATE TABLE IF NOT EXISTS financial_trade.fact_trade
(
    trade_id STRING,
    customer_id STRING,
    account_id STRING,
    security STRING,
    trade_timestamp TIMESTAMP,
    trade_date DATE,
    trade_year INT64,
    trade_month INT64,
    quantity INT64,
    price FLOAT64,
    trade_amount FLOAT64,
    trade_amount_inr FLOAT64,
    currency STRING,
    exchange STRING,
    processing_timestamp TIMESTAMP,
    batch_id STRING
)
PARTITION BY trade_date
CLUSTER BY customer_id, security;

-- ==========================================================
-- CUSTOMER DIMENSION
-- ==========================================================

CREATE TABLE IF NOT EXISTS financial_trade.dim_customer
(
    customer_id STRING,
    first_name STRING,
    last_name STRING,
    city STRING,
    country STRING,
    kyc_status STRING
);

-- ==========================================================
-- ACCOUNT DIMENSION
-- ==========================================================

CREATE TABLE IF NOT EXISTS financial_trade.dim_account
(
    account_id STRING,
    customer_id STRING,
    account_type STRING,
    branch_code STRING,
    opening_balance FLOAT64,
    status STRING
);

-- ==========================================================
-- SECURITY DIMENSION
-- ==========================================================

CREATE TABLE IF NOT EXISTS financial_trade.dim_security
(
    security STRING,
    company_name STRING,
    sector STRING
);

-- ==========================================================
-- REJECT TABLE
-- ==========================================================

CREATE TABLE IF NOT EXISTS financial_trade.reject_trade
(
    trade_id STRING,
    reject_reason STRING,
    trade_timestamp TIMESTAMP,
    batch_id STRING
);