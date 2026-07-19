import os
import sys
from pathlib import Path

from pyspark.sql import SparkSession


def _configure_windows_hadoop_home() -> str | None:
    """
    Ensure HADOOP_HOME is available for Spark local filesystem operations on Windows.
    """

    if not sys.platform.startswith("win"):
        return None

    hadoop_home = os.environ.get("HADOOP_HOME") or os.environ.get("hadoop.home.dir")

    if not hadoop_home:
        default_home = Path("C:/hadoop")
        if default_home.exists():
            hadoop_home = str(default_home)

    if not hadoop_home:
        return None

    os.environ["HADOOP_HOME"] = hadoop_home
    os.environ["hadoop.home.dir"] = hadoop_home

    hadoop_bin = Path(hadoop_home) / "bin"
    current_path = os.environ.get("PATH", "")
    if hadoop_bin.exists() and str(hadoop_bin) not in current_path:
        os.environ["PATH"] = f"{hadoop_bin}{os.pathsep}{current_path}"

    return hadoop_home


def get_spark(app_name: str = "Financial Trade Platform") -> SparkSession:
    """
    Create and return Spark Session.
    """

    hadoop_home = _configure_windows_hadoop_home()

    spark = (
        SparkSession.builder
        .appName(app_name)
        .master("local[*]")
        .config("spark.sql.shuffle.partitions", "8")
        .config("spark.sql.session.timeZone", "UTC")
        .config("spark.hadoop.hadoop.home.dir", hadoop_home or "")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")

    return spark