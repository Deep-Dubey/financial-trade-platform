-- ==========================================================
-- DAILY TRADE SUMMARY
-- ==========================================================

CREATE OR REPLACE VIEW financial_trade.vw_daily_trade_summary AS

SELECT

    trade_date,

    COUNT(*) AS total_trades,

    SUM(quantity) AS total_quantity,

    SUM(trade_amount_inr) AS total_amount,

    AVG(trade_amount_inr) AS average_trade

FROM financial_trade.fact_trade

GROUP BY trade_date;

-- ==========================================================
-- CUSTOMER SUMMARY
-- ==========================================================

CREATE OR REPLACE VIEW financial_trade.vw_customer_summary AS

SELECT

    c.customer_id,

    CONCAT(c.first_name,' ',c.last_name) customer_name,

    c.city,

    c.country,

    COUNT(f.trade_id) total_trades,

    SUM(f.trade_amount_inr) total_amount

FROM financial_trade.fact_trade f

JOIN financial_trade.dim_customer c

ON f.customer_id = c.customer_id

GROUP BY

    c.customer_id,

    customer_name,

    c.city,

    c.country;

-- ==========================================================
-- ACCOUNT SUMMARY
-- ==========================================================

CREATE OR REPLACE VIEW financial_trade.vw_account_summary AS

SELECT

    a.account_id,

    a.account_type,

    a.branch_code,

    COUNT(f.trade_id) total_trades,

    SUM(f.trade_amount_inr) total_amount

FROM financial_trade.fact_trade f

JOIN financial_trade.dim_account a

ON f.account_id = a.account_id

GROUP BY

    a.account_id,

    a.account_type,

    a.branch_code;

-- ==========================================================
-- SECURITY SUMMARY
-- ==========================================================

CREATE OR REPLACE VIEW financial_trade.vw_security_summary AS

SELECT

    s.security,

    s.company_name,

    s.sector,

    COUNT(f.trade_id) total_trades,

    SUM(f.trade_amount_inr) total_amount,

    AVG(f.trade_amount_inr) average_trade

FROM financial_trade.fact_trade f

JOIN financial_trade.dim_security s

ON f.security = s.security

GROUP BY

    s.security,

    s.company_name,

    s.sector;

-- ==========================================================
-- HIGH VALUE TRADES
-- ==========================================================

CREATE OR REPLACE VIEW financial_trade.vw_high_value_trades AS

SELECT *

FROM financial_trade.fact_trade

WHERE trade_amount_inr > 1000000;

-- ==========================================================
-- EXCHANGE SUMMARY
-- ==========================================================

CREATE OR REPLACE VIEW financial_trade.vw_exchange_summary AS

SELECT

    exchange,

    COUNT(*) total_trades,

    SUM(trade_amount_inr) total_amount,

    AVG(trade_amount_inr) average_trade

FROM financial_trade.fact_trade

GROUP BY exchange;

-- ==========================================================
-- CURRENCY SUMMARY
-- ==========================================================

CREATE OR REPLACE VIEW financial_trade.vw_currency_summary AS

SELECT

    currency,

    COUNT(*) total_trades,

    SUM(trade_amount) total_amount

FROM financial_trade.fact_trade

GROUP BY currency;

-- ==========================================================
-- MONTHLY SUMMARY
-- ==========================================================

CREATE OR REPLACE VIEW financial_trade.vw_monthly_summary AS

SELECT

    trade_year,

    trade_month,

    COUNT(*) total_trades,

    SUM(trade_amount_inr) total_amount

FROM financial_trade.fact_trade

GROUP BY

    trade_year,

    trade_month;

-- ==========================================================
-- TOP 10 CUSTOMERS
-- ==========================================================

CREATE OR REPLACE VIEW financial_trade.vw_top_customers AS

SELECT

    customer_id,

    SUM(trade_amount_inr) total_amount

FROM financial_trade.fact_trade

GROUP BY customer_id

ORDER BY total_amount DESC

LIMIT 10;

-- ==========================================================
-- TOP 10 SECURITIES
-- ==========================================================

CREATE OR REPLACE VIEW financial_trade.vw_top_securities AS

SELECT

    security,

    SUM(trade_amount_inr) total_amount

FROM financial_trade.fact_trade

GROUP BY security

ORDER BY total_amount DESC

LIMIT 10;

-- ==========================================================
-- CITY SUMMARY
-- ==========================================================

CREATE OR REPLACE VIEW financial_trade.vw_city_summary AS

SELECT

    c.city,

    COUNT(f.trade_id) total_trades,

    SUM(f.trade_amount_inr) total_amount

FROM financial_trade.fact_trade f

JOIN financial_trade.dim_customer c

ON f.customer_id = c.customer_id

GROUP BY c.city;

-- ==========================================================
-- COUNTRY SUMMARY
-- ==========================================================

CREATE OR REPLACE VIEW financial_trade.vw_country_summary AS

SELECT

    c.country,

    COUNT(f.trade_id) total_trades,

    SUM(f.trade_amount_inr) total_amount

FROM financial_trade.fact_trade f

JOIN financial_trade.dim_customer c

ON f.customer_id = c.customer_id

GROUP BY c.country;

-- ==========================================================
-- KYC SUMMARY
-- ==========================================================

CREATE OR REPLACE VIEW financial_trade.vw_kyc_summary AS

SELECT

    c.kyc_status,

    COUNT(*) customers

FROM financial_trade.dim_customer c

GROUP BY c.kyc_status;

-- ==========================================================
-- REJECT SUMMARY
-- ==========================================================

CREATE OR REPLACE VIEW financial_trade.vw_reject_summary AS

SELECT

    reject_reason,

    COUNT(*) total_records

FROM financial_trade.reject_trade

GROUP BY reject_reason;