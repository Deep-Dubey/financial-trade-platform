from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    col,
    current_timestamp,
    concat,
    lit,
    to_date,
    year,
    month,
    when
)

# ==========================================================
# CALCULATIONS
# ==========================================================

def calculate_trade_amount(df: DataFrame) -> DataFrame:
    """
    Calculate total trade amount.
    """

    return df.withColumn(
        "trade_amount",
        col("quantity") * col("price")
    )


# ==========================================================
# METADATA
# ==========================================================

def add_processing_timestamp(df: DataFrame) -> DataFrame:
    """
    Add ETL processing timestamp.
    """

    return df.withColumn(
        "processing_timestamp",
        current_timestamp()
    )


def add_batch_id(df: DataFrame) -> DataFrame:
    """
    Generate Batch ID.
    """

    return df.withColumn(
        "batch_id",
        concat(
            lit("BATCH_"),
            current_timestamp().cast("string")
        )
    )


# ==========================================================
# DATE DIMENSIONS
# ==========================================================

def add_trade_date(df: DataFrame) -> DataFrame:
    """
    Extract Trade Date.
    """

    return df.withColumn(
        "trade_date",
        to_date(col("trade_timestamp"))
    )


def add_trade_year(df: DataFrame) -> DataFrame:
    """
    Extract Trade Year.
    """

    return df.withColumn(
        "trade_year",
        year(col("trade_timestamp"))
    )


def add_trade_month(df: DataFrame) -> DataFrame:
    """
    Extract Trade Month.
    """

    return df.withColumn(
        "trade_month",
        month(col("trade_timestamp"))
    )


# ==========================================================
# CUSTOMER JOIN
# ==========================================================

def join_customer(
    trade_df: DataFrame,
    customer_df: DataFrame
) -> DataFrame:
    """
    Join Customer Master.
    """

    return trade_df.join(

        customer_df.select(
            "customer_id",
            "first_name",
            "last_name",
            "city",
            "country",
            "kyc_status"
        ),

        "customer_id",

        "left"
    )


# ==========================================================
# ACCOUNT JOIN
# ==========================================================

def join_account(
    trade_df: DataFrame,
    account_df: DataFrame
) -> DataFrame:
    """
    Join Account Master.
    """

    return trade_df.join(

        account_df.select(
            "account_id",
            "account_type",
            "branch_code",
            "opening_balance",
            "status"
        ),

        "account_id",

        "left"
    )


# ==========================================================
# SECURITY JOIN
# ==========================================================

def join_security(
    trade_df: DataFrame,
    security_df: DataFrame
) -> DataFrame:
    """
    Join Security Master.
    """

    return trade_df.join(

        security_df.select(
            "security",
            "company_name",
            "sector"
        ),

        "security",

        "left"
    )


# ==========================================================
# EXCHANGE RATE JOIN
# ==========================================================

def join_exchange_rate(
    trade_df: DataFrame,
    exchange_df: DataFrame
) -> DataFrame:
    """
    Join exchange rates to convert every trade into INR.
    Prevent duplicate records by keeping only one
    exchange rate per currency per date.
    """

    # Keep only INR conversion rates
    exchange_df = exchange_df.filter(
        col("to_currency") == "INR"
    )

    # Remove duplicate exchange-rate rows
    exchange_df = exchange_df.dropDuplicates(
        [
            "rate_date",
            "from_currency"
        ]
    )

    # Select only required columns
    exchange_df = exchange_df.select(

        "rate_date",

        "from_currency",

        "exchange_rate"

    )

    # Join

    trade_df = trade_df.join(

        exchange_df,

        (

            (trade_df.currency == exchange_df.from_currency)

            &

            (trade_df.trade_date == exchange_df.rate_date)

        ),

        "left"

    )

    return trade_df


# ==========================================================
# CURRENCY CONVERSION
# ==========================================================

def convert_currency_to_inr(
    df: DataFrame
) -> DataFrame:
    """
    Convert all trades to INR.
    """

    return df.withColumn(

        "trade_amount_inr",

        when(
            col("currency") == "INR",
            col("trade_amount")
        ).otherwise(
            col("trade_amount") * col("exchange_rate")
        )

    )


# ==========================================================
# CUSTOMER DIMENSION
# ==========================================================

def build_dim_customer(
    df: DataFrame
) -> DataFrame:
    """
    Customer Dimension.
    """

    return (

        df.select(

            "customer_id",

            "first_name",

            "last_name",

            "city",

            "country",

            "kyc_status"

        )

        .dropDuplicates(["customer_id"])

    )


# ==========================================================
# ACCOUNT DIMENSION
# ==========================================================

def build_dim_account(
    df: DataFrame
) -> DataFrame:
    """
    Account Dimension.
    """

    return (

        df.select(

            "account_id",

            "customer_id",

            "account_type",

            "branch_code",

            "opening_balance",

            "status"

        )

        .dropDuplicates(["account_id"])

    )


# ==========================================================
# SECURITY DIMENSION
# ==========================================================

def build_dim_security(
    df: DataFrame
) -> DataFrame:
    """
    Security Dimension.
    """

    return (

        df.select(

            "security",

            "company_name",

            "sector"

        )

        .dropDuplicates(["security"])

    )


# ==========================================================
# FACT TRADE
# ==========================================================

def build_fact_trade(
    df: DataFrame
) -> DataFrame:
    """
    Fact Trade Table.
    """

    return df.select(

        "trade_id",

        "customer_id",

        "account_id",

        "security",

        "trade_timestamp",

        "trade_date",

        "trade_year",

        "trade_month",

        "quantity",

        "price",

        "trade_amount",

        "trade_amount_inr",

        "currency",

        "exchange",

        "processing_timestamp",

        "batch_id"

    )