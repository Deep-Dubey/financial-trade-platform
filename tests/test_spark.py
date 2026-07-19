from pyspark.sql import SparkSession


def test_spark_session():

    spark = (
        SparkSession.builder
        .master("local[*]")
        .appName("PySpark Test")
        .getOrCreate()
    )

    assert spark is not None

    spark.stop()