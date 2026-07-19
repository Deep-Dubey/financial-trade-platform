from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    col,
    current_timestamp,
    count
)

# ==========================================================
# CONSTANTS
# ==========================================================

SUPPORTED_CURRENCIES = [
    "USD",
    "INR",
    "EUR"
]

SUPPORTED_EXCHANGES = [
    "NYSE",
    "NASDAQ",
    "NSE",
    "BSE",
    "LSE"
]

HIGH_VALUE_LIMIT = 1000000

# ==========================================================
# BASIC DATA QUALITY VALIDATIONS
# ==========================================================

def validate_null_trade_id(df: DataFrame) -> DataFrame:
    """
    Records having NULL trade_id.
    """

    return df.filter(
        col("trade_id").isNull()
    )


def validate_duplicate_trade_id(df: DataFrame) -> DataFrame:
    """
    Return complete duplicate trade records.
    """

    duplicate_ids = (

        df.groupBy("trade_id")

        .agg(count("*").alias("cnt"))

        .filter(col("cnt") > 1)

        .select("trade_id")

    )

    return df.join(
        duplicate_ids,
        "trade_id",
        "inner"
    )


def validate_negative_price(df: DataFrame) -> DataFrame:
    """
    Price must be greater than zero.
    """

    return df.filter(
        col("price") <= 0
    )


def validate_invalid_quantity(df: DataFrame) -> DataFrame:
    """
    Quantity must be greater than zero.
    """

    return df.filter(
        col("quantity") <= 0
    )


def validate_invalid_currency(df: DataFrame) -> DataFrame:
    """
    Unsupported currency.
    """

    return df.filter(

        ~col("currency").isin(

            SUPPORTED_CURRENCIES

        )

    )


def validate_invalid_exchange(df: DataFrame) -> DataFrame:
    """
    Unsupported exchange.
    """

    return df.filter(

        ~col("exchange").isin(

            SUPPORTED_EXCHANGES

        )

    )
# ==========================================================
# BUSINESS VALIDATIONS
# ==========================================================

def validate_customer_exists(
    trade_df: DataFrame,
    customer_df: DataFrame
) -> DataFrame:
    """
    Return trade records whose customer_id
    is not present in Customer Master.
    """

    return trade_df.join(

        customer_df.select(
            "customer_id"
        ),

        "customer_id",

        "left_anti"

    )


def validate_account_exists(
    trade_df: DataFrame,
    account_df: DataFrame
) -> DataFrame:
    """
    Return trade records whose account_id
    is not present in Account Master.
    """

    return trade_df.join(

        account_df.select(
            "account_id"
        ),

        "account_id",

        "left_anti"

    )


def validate_security_exists(
    trade_df: DataFrame,
    security_df: DataFrame
) -> DataFrame:
    """
    Return trade records whose security
    is not present in Security Master.
    """

    return trade_df.join(

        security_df.select(
            "security"
        ),

        "security",

        "left_anti"

    )


def validate_future_trade(
    trade_df: DataFrame
) -> DataFrame:
    """
    Return future dated trades.
    """

    return trade_df.filter(

        col("trade_timestamp") >

        current_timestamp()

    )


def validate_high_value_trade(
    trade_df: DataFrame
) -> DataFrame:
    """
    High Value Trade

    Threshold = 10 Lakhs
    """

    return trade_df.filter(

        (col("quantity") * col("price"))

        >

        HIGH_VALUE_LIMIT

    )


# ==========================================================
# OPTIONAL VALIDATIONS
# ==========================================================

def validate_null_customer_id(
    trade_df: DataFrame
) -> DataFrame:
    """
    Customer ID should not be NULL.
    """

    return trade_df.filter(

        col("customer_id").isNull()

    )


def validate_null_account_id(
    trade_df: DataFrame
) -> DataFrame:
    """
    Account ID should not be NULL.
    """

    return trade_df.filter(

        col("account_id").isNull()

    )


def validate_null_security(
    trade_df: DataFrame
) -> DataFrame:
    """
    Security should not be NULL.
    """

    return trade_df.filter(

        col("security").isNull()

    )


def validate_zero_trade_amount(
    trade_df: DataFrame
) -> DataFrame:
    """
    Quantity × Price should not be zero.
    """

    return trade_df.filter(

        (col("quantity") * col("price")) == 0

    )


def validate_negative_trade_amount(
    trade_df: DataFrame
) -> DataFrame:
    """
    Quantity × Price should not be negative.
    """

    return trade_df.filter(

        (col("quantity") * col("price")) < 0

    )
# ==========================================================
# SUMMARY REPORT
# ==========================================================

def generate_validation_report(
    trade_df: DataFrame,
    customer_df: DataFrame,
    account_df: DataFrame,
    security_df: DataFrame
) -> dict:
    """
    Generate complete validation report.
    """

    report = {

        "null_trade_id":
            validate_null_trade_id(
                trade_df
            ).count(),

        "duplicate_trade_id":
            validate_duplicate_trade_id(
                trade_df
            ).count(),

        "negative_price":
            validate_negative_price(
                trade_df
            ).count(),

        "invalid_quantity":
            validate_invalid_quantity(
                trade_df
            ).count(),

        "invalid_currency":
            validate_invalid_currency(
                trade_df
            ).count(),

        "invalid_exchange":
            validate_invalid_exchange(
                trade_df
            ).count(),

        "invalid_customer":
            validate_customer_exists(
                trade_df,
                customer_df
            ).count(),

        "invalid_account":
            validate_account_exists(
                trade_df,
                account_df
            ).count(),

        "invalid_security":
            validate_security_exists(
                trade_df,
                security_df
            ).count(),

        "future_trade":
            validate_future_trade(
                trade_df
            ).count(),

        "high_value_trade":
            validate_high_value_trade(
                trade_df
            ).count(),

        "null_customer":
            validate_null_customer_id(
                trade_df
            ).count(),

        "null_account":
            validate_null_account_id(
                trade_df
            ).count(),

        "null_security":
            validate_null_security(
                trade_df
            ).count(),

        "zero_trade_amount":
            validate_zero_trade_amount(
                trade_df
            ).count(),

        "negative_trade_amount":
            validate_negative_trade_amount(
                trade_df
            ).count()

    }

    return report


# ==========================================================
# VALID RECORDS
# ==========================================================

def get_valid_records(
    trade_df: DataFrame,
    reject_df: DataFrame
) -> DataFrame:
    """
    Return only valid trade records.
    """

    return trade_df.join(

        reject_df

        .select("trade_id")

        .distinct(),

        "trade_id",

        "left_anti"

    )


# ==========================================================
# MERGE REJECT RECORDS
# ==========================================================

def get_all_reject_records(
    duplicate_df: DataFrame,
    currency_df: DataFrame,
    exchange_df: DataFrame,
    customer_df: DataFrame,
    account_df: DataFrame,
    security_df: DataFrame
) -> DataFrame:
    """
    Merge all reject DataFrames.
    """

    reject_df = duplicate_df

    reject_df = reject_df.unionByName(
        currency_df,
        allowMissingColumns=True
    )

    reject_df = reject_df.unionByName(
        exchange_df,
        allowMissingColumns=True
    )

    reject_df = reject_df.unionByName(
        customer_df,
        allowMissingColumns=True
    )

    reject_df = reject_df.unionByName(
        account_df,
        allowMissingColumns=True
    )

    reject_df = reject_df.unionByName(
        security_df,
        allowMissingColumns=True
    )

    return reject_df.dropDuplicates(
        ["trade_id"]
    )


# ==========================================================
# PRINT VALIDATION REPORT
# ==========================================================

def print_validation_report(
    report: dict
):
    """
    Print validation report.
    """

    print("\n")
    print("=" * 80)
    print("VALIDATION REPORT")
    print("=" * 80)

    for key, value in report.items():

        print(
            f"{key:35}: {value}"
        )