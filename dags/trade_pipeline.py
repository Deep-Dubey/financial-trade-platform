from datetime import datetime, timedelta
from pathlib import Path
import subprocess

from airflow import DAG
from airflow.operators.empty import EmptyOperator
from airflow.operators.python import PythonOperator

# ==========================================================
# Default Arguments
# ==========================================================

default_args = {
    "owner": "Deep Dubey",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 3,
    "retry_delay": timedelta(minutes=5)
}

# ==========================================================
# Helper Functions
# ==========================================================

PROJECT_ROOT = Path.home() / "financial-trade-platform"


def run_trade_pipeline():
    """
    Execute complete Spark ETL pipeline.
    """

    command = [
        "python",
        "-m",
        "spark.trade_processing"
    ]

    result = subprocess.run(
        command,
        cwd=str(PROJECT_ROOT),
        check=True
    )

    return result.returncode


def validate_output():
    """
    Verify output folder exists.
    """

    output_path = PROJECT_ROOT / "output"

    if not output_path.exists():

        raise Exception(
            "Output folder not found."
        )

    print("Output validation successful.")
    
# ==========================================================
# DAG Definition
# ==========================================================

with DAG(

    dag_id="financial_trade_platform",

    description="Financial Trade Platform ETL Pipeline",

    start_date=datetime(2026, 7, 19),

    schedule="0 9 * * *",

    catchup=False,

    default_args=default_args,

    max_active_runs=1,

    tags=[
        "finance",
        "spark",
        "gcp",
        "bigquery"
    ]

) as dag:

    # ======================================================
    # Start
    # ======================================================

    start = EmptyOperator(

        task_id="start"

    )

    # ======================================================
    # Run Spark ETL
    # ======================================================

    run_etl = PythonOperator(

        task_id="run_trade_pipeline",

        python_callable=run_trade_pipeline

    )

    # ======================================================
    # Validate Output
    # ======================================================

    validate = PythonOperator(

        task_id="validate_output",

        python_callable=validate_output

    )

    # ======================================================
    # End
    # ======================================================

    end = EmptyOperator(

        task_id="end"

    )

    # ======================================================
    # Pipeline
    # ======================================================

    start >> run_etl >> validate >> end