from pyspark.sql import SparkSession

from spark.validation import (
    validate_null_trade_id,
    validate_duplicate_trade_id,
    validate_negative_price
)

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("Validation Test")
    .getOrCreate()
)


def test_null_trade_validation():

    data = [
        (None, 100.0),
        ("TRD001", 200.0)
    ]

    df = spark.createDataFrame(
        data,
        ["trade_id", "price"]
    )

    rejected = validate_null_trade_id(df)

    assert rejected.count() == 1


def test_negative_price_validation():

    data = [
        ("TRD001", 100.0),
        ("TRD002", -10.0)
    ]

    df = spark.createDataFrame(
        data,
        ["trade_id", "price"]
    )

    rejected = validate_negative_price(df)

    assert rejected.count() == 1


def test_duplicate_trade_validation():

    data = [
        ("TRD001",),
        ("TRD001",),
        ("TRD002",)
    ]

    df = spark.createDataFrame(
        data,
        ["trade_id"]
    )

    duplicate = validate_duplicate_trade_id(df)

    assert duplicate.count() == 2