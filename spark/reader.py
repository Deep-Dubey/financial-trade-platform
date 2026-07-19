from pathlib import Path

from pyspark.sql import DataFrame
from pyspark.sql import SparkSession

from spark.schemas import (
    trade_schema,
    customer_schema,
    account_schema,
    security_schema,
    exchange_rate_schema
)


class Reader:

    @staticmethod
    def read_csv(
        spark: SparkSession,
        file_path: Path,
        schema
    ) -> DataFrame:

        return (
            spark.read
            .option("header", True)
            .schema(schema)
            .csv(str(file_path))
        )


    @staticmethod
    def read_trades(
        spark: SparkSession,
        file_path: Path
    ) -> DataFrame:

        return Reader.read_csv(
            spark,
            file_path,
            trade_schema
        )


    @staticmethod
    def read_customers(
        spark: SparkSession,
        file_path: Path
    ) -> DataFrame:

        return Reader.read_csv(
            spark,
            file_path,
            customer_schema
        )


    @staticmethod
    def read_accounts(
        spark: SparkSession,
        file_path: Path
    ) -> DataFrame:

        return Reader.read_csv(
            spark,
            file_path,
            account_schema
        )


    @staticmethod
    def read_security_master(
        spark: SparkSession,
        file_path: Path
    ) -> DataFrame:

        return Reader.read_csv(
            spark,
            file_path,
            security_schema
        )


    @staticmethod
    def read_exchange_rates(
        spark: SparkSession,
        file_path: Path
    ) -> DataFrame:

        return Reader.read_csv(
            spark,
            file_path,
            exchange_rate_schema
        )