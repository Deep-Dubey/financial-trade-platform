from pyspark.sql.types import (
    StructType,
    StructField,
    StringType,
    IntegerType,
    DoubleType,
    TimestampType,
    DateType
)

# -------------------------
# Trade Schema
# -------------------------
trade_schema = StructType([
    StructField("trade_id", StringType(), False),
    StructField("account_id", StringType(), False),
    StructField("customer_id", StringType(), False),
    StructField("security", StringType(), False),
    StructField("quantity", IntegerType(), False),
    StructField("price", DoubleType(), False),
    StructField("currency", StringType(), False),
    StructField("exchange", StringType(), False),
    StructField("trade_timestamp", TimestampType(), False)
])

# -------------------------
# Customer Schema
# -------------------------
customer_schema = StructType([
    StructField("customer_id", StringType(), False),
    StructField("first_name", StringType(), True),
    StructField("last_name", StringType(), True),
    StructField("email", StringType(), True),
    StructField("phone", StringType(), True),
    StructField("city", StringType(), True),
    StructField("country", StringType(), True),
    StructField("kyc_status", StringType(), True),
    StructField("customer_since", DateType(), True)
])

# -------------------------
# Account Schema
# -------------------------
account_schema = StructType([
    StructField("account_id", StringType(), False),
    StructField("customer_id", StringType(), False),
    StructField("account_type", StringType(), True),
    StructField("branch_code", StringType(), True),
    StructField("currency", StringType(), True),
    StructField("opening_balance", DoubleType(), True),
    StructField("status", StringType(), True),
    StructField("opened_date", DateType(), True)
])

# -------------------------
# Security Schema
# -------------------------
security_schema = StructType([
    StructField("security", StringType(), False),
    StructField("company_name", StringType(), True),
    StructField("sector", StringType(), True),
    StructField("exchange", StringType(), True),
    StructField("currency", StringType(), True)
])

# -------------------------
# Exchange Rate Schema
# -------------------------
exchange_rate_schema = StructType([
    StructField("rate_date", DateType(), False),
    StructField("from_currency", StringType(), False),
    StructField("to_currency", StringType(), False),
    StructField("exchange_rate", DoubleType(), False)
])