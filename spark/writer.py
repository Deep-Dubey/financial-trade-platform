import shutil
import sys
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq
from py4j.protocol import Py4JJavaError
from pyspark.sql import DataFrame


# ==========================================================
# Create Output Directory
# ==========================================================

def create_output_directory(path: Path):

    path.mkdir(
        parents=True,
        exist_ok=True
    )


def _is_windows_hadoop_home_error(error: Exception) -> bool:

    if not isinstance(error, Py4JJavaError):
        return False

    message = str(error)

    return (
        "HADOOP_HOME and hadoop.home.dir are unset" in message
        or "winutils.exe" in message
    )


def _records_to_table(records: list[dict], columns: list[str]) -> pa.Table:

    if records:
        return pa.Table.from_pylist(records)

    return pa.table({column: [] for column in columns})


def _write_with_pyarrow_fallback(
    df: DataFrame,
    output_path: Path,
    partition_cols: list[str] | None = None
):
    """
    Fallback writer for Windows environments without winutils.exe.
    """

    if output_path.exists():
        shutil.rmtree(output_path)

    create_output_directory(output_path)

    rows = [row.asDict(recursive=True) for row in df.toLocalIterator()]

    if not partition_cols:
        table = _records_to_table(rows, df.columns)
        pq.write_table(table, output_path / "part-00000.parquet")
        return

    grouped: dict[tuple, list[dict]] = {}

    for row in rows:
        key = tuple(row.get(col) for col in partition_cols)
        grouped.setdefault(key, []).append(row)

    non_partition_cols = [c for c in df.columns if c not in partition_cols]

    for keys, group_rows in grouped.items():
        partition_path = output_path

        for col, value in zip(partition_cols, keys):
            partition_value = "null" if value is None else str(value)
            partition_path = partition_path / f"{col}={partition_value}"

        create_output_directory(partition_path)
        stripped_rows = [
            {k: v for k, v in row.items() if k not in partition_cols}
            for row in group_rows
        ]
        table = _records_to_table(stripped_rows, non_partition_cols)
        pq.write_table(table, partition_path / "part-00000.parquet")


def _safe_parquet_write(
    df: DataFrame,
    output_path: Path,
    partition_cols: list[str] | None = None
):

    try:
        writer = df.write.mode("overwrite")

        if partition_cols:
            writer = writer.partitionBy(*partition_cols)

        writer.parquet(str(output_path))
    except Exception as error:
        if sys.platform.startswith("win") and _is_windows_hadoop_home_error(error):
            _write_with_pyarrow_fallback(df, output_path, partition_cols)
            return

        raise


# ==========================================================
# Write Dimension Table
# ==========================================================

def write_dimension(
    df: DataFrame,
    output_path: str
):

    _safe_parquet_write(df, Path(output_path))


# ==========================================================
# Write Fact Table
# ==========================================================

def write_fact(
    df: DataFrame,
    output_path: str
):

    _safe_parquet_write(
        df,
        Path(output_path),
        partition_cols=["trade_year", "trade_month"]
    )


# ==========================================================
# Write All Tables
# ==========================================================


def write_all_tables(
    fact_trade,
    dim_customer,
    dim_account,
    dim_security,
    project_root
):

    output_path = project_root / "output"

    _safe_parquet_write(fact_trade, output_path / "fact_trade")
    _safe_parquet_write(dim_customer, output_path / "dim_customer")
    _safe_parquet_write(dim_account, output_path / "dim_account")
    _safe_parquet_write(dim_security, output_path / "dim_security")