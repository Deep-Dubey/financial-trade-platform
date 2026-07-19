from pathlib import Path
import sys

# ==========================================================
# Add Project Root to Python Path
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

# ==========================================================
# Imports
# ==========================================================

from common.config_loader import ConfigLoader
from common.logger import Logger
from gcp.storage import StorageManager
from gcp.bigquery_loader import BigQueryLoader
from spark.audit import Audit
from spark.common import get_spark
from spark.reader import Reader
from spark.rejects import RejectHandler
from spark.incremental import IncrementalLoader
from spark.validation import (
    generate_validation_report,
    validate_duplicate_trade_id,
    validate_invalid_currency,
    validate_invalid_exchange,
    validate_customer_exists,
    validate_account_exists,
    validate_security_exists,
    get_valid_records
)

from spark.transformations import (
    calculate_trade_amount,
    add_processing_timestamp,
    add_batch_id,
    add_trade_date,
    add_trade_year,
    add_trade_month,
    join_customer,
    join_account,
    join_security,
    join_exchange_rate,
    convert_currency_to_inr,
    build_dim_customer,
    build_dim_account,
    build_dim_security,
    build_fact_trade
)

from spark.writer import write_all_tables

# ==========================================================
# Logger
# ==========================================================

logger = Logger.get_logger()

# ==========================================================
# Main
# ==========================================================

def main():

    logger.info("=" * 80)
    logger.info("Financial Trade Platform ETL Started")
    logger.info("=" * 80)

    project_root = Path(__file__).resolve().parent.parent

    config = ConfigLoader.load("dev")

    spark = get_spark("Financial Trade Platform")
    
    incremental_loader = IncrementalLoader()

    audit = Audit()

    storage = StorageManager("dev")

    loader = BigQueryLoader("dev")

    try:

        # ======================================================
        # Input Paths
        # ======================================================

        trade_path = (
            project_root /
            ConfigLoader.get_input_path(
                "dev",
                "trades"
            )
        )

        customer_path = (
            project_root /
            ConfigLoader.get_input_path(
                "dev",
                "customers"
            )
        )

        account_path = (
            project_root /
            ConfigLoader.get_input_path(
                "dev",
                "accounts"
            )
        )

        security_path = (
            project_root /
            ConfigLoader.get_input_path(
                "dev",
                "security_master"
            )
        )

        exchange_rate_path = (
            project_root /
            ConfigLoader.get_input_path(
                "dev",
                "exchange_rates"
            )
        )

        # ======================================================
        # Read Source Files
        # ======================================================

        logger.info("Reading Source Files")
        
        # ======================================================
        # Find New Trade Files
        # ======================================================

        new_trade_files = incremental_loader.get_new_trade_files()

        if not new_trade_files:

            logger.info("=" * 80)
            logger.info("NO NEW FILES FOUND")
            logger.info("=" * 80)

            return

        logger.info("=" * 80)
        logger.info("NEW TRADE FILES")
        logger.info("=" * 80)

        for file in new_trade_files:

            logger.info(file.name)

        trade_df = Reader.read_trades(
            spark,
            trade_path
        )

        customer_df = Reader.read_customers(
            spark,
            customer_path
        )

        account_df = Reader.read_accounts(
            spark,
            account_path
        )

        security_df = Reader.read_security_master(
            spark,
            security_path
        )

        exchange_rate_df = Reader.read_exchange_rates(
            spark,
            exchange_rate_path
        )

        logger.info("Source Files Read Successfully")

        audit.set_input_records(
            trade_df.count(),
            customer_df.count(),
            account_df.count(),
            security_df.count()
        )

        logger.info(f"Trades          : {trade_df.count()}")
        logger.info(f"Customers       : {customer_df.count()}")
        logger.info(f"Accounts        : {account_df.count()}")
        logger.info(f"Securities      : {security_df.count()}")
        logger.info(f"Exchange Rates  : {exchange_rate_df.count()}")

        # ======================================================
        # Validation
        # ======================================================

        logger.info("=" * 80)
        logger.info("RUNNING VALIDATION")
        logger.info("=" * 80)

        report = generate_validation_report(
            trade_df,
            customer_df,
            account_df,
            security_df
        )

        for key, value in report.items():
            logger.info(f"{key:30}: {value}")

        audit.set_validation(report)

        # ======================================================
        # Build Reject Records
        # ======================================================

        logger.info("=" * 80)
        logger.info("BUILDING REJECT RECORDS")
        logger.info("=" * 80)

        duplicate_df = RejectHandler.add_reason(
            validate_duplicate_trade_id(trade_df),
            "Duplicate Trade ID"
        )

        currency_df = RejectHandler.add_reason(
            validate_invalid_currency(trade_df),
            "Invalid Currency"
        )

        exchange_df = RejectHandler.add_reason(
            validate_invalid_exchange(trade_df),
            "Invalid Exchange"
        )

        customer_invalid_df = RejectHandler.add_reason(
            validate_customer_exists(
                trade_df,
                customer_df
            ),
            "Customer Not Found"
        )

        account_invalid_df = RejectHandler.add_reason(
            validate_account_exists(
                trade_df,
                account_df
            ),
            "Account Not Found"
        )

        security_invalid_df = RejectHandler.add_reason(
            validate_security_exists(
                trade_df,
                security_df
            ),
            "Security Not Found"
        )

        reject_df = RejectHandler.merge_rejects(
            [
                duplicate_df,
                currency_df,
                exchange_df,
                customer_invalid_df,
                account_invalid_df,
                security_invalid_df
            ]
        )

        logger.info(
            f"Rejected Records : {reject_df.count()}"
        )

        # ======================================================
        # Filter Valid Records
        # ======================================================

        logger.info("=" * 80)
        logger.info("FILTERING VALID RECORDS")
        logger.info("=" * 80)

        trade_df = get_valid_records(
            trade_df,
            reject_df
        )

        logger.info(
            f"Valid Records : {trade_df.count()}"
        )

        # ======================================================
        # Transformations
        # ======================================================

        logger.info("=" * 80)
        logger.info("APPLYING TRANSFORMATIONS")
        logger.info("=" * 80)

        trade_df = calculate_trade_amount(trade_df)

        trade_df = add_processing_timestamp(trade_df)

        trade_df = add_batch_id(trade_df)

        trade_df = add_trade_date(trade_df)

        trade_df = add_trade_year(trade_df)

        trade_df = add_trade_month(trade_df)

        trade_df = join_customer(
            trade_df,
            customer_df
        )

        trade_df = join_account(
            trade_df,
            account_df
        )

        trade_df = join_security(
            trade_df,
            security_df
        )

        logger.info("=" * 80)
        logger.info("Exchange Rate Join")
        logger.info("=" * 80)

        logger.info(
            f"Trades Before Join : {trade_df.count()}"
        )

        trade_df = join_exchange_rate(
            trade_df,
            exchange_rate_df
        )

        logger.info(
            f"Trades After Join : {trade_df.count()}"
        )

        trade_df = convert_currency_to_inr(
            trade_df
        )

        trade_df = convert_currency_to_inr(
            trade_df
        )

        logger.info("Transformation Completed Successfully")
        
        # ======================================================
        # Build Star Schema
        # ======================================================

        logger.info("=" * 80)
        logger.info("BUILDING STAR SCHEMA")
        logger.info("=" * 80)

        dim_customer = build_dim_customer(
            trade_df
        )

        dim_account = build_dim_account(
            trade_df
        )

        dim_security = build_dim_security(
            trade_df
        )

        fact_trade = build_fact_trade(
            trade_df
        )

        # ======================================================
        # Audit Output
        # ======================================================

        audit.set_output_records(
            fact_trade.count(),
            dim_customer.count(),
            dim_account.count(),
            dim_security.count()
        )

        audit.audit["reject_records"] = reject_df.count()

        # ======================================================
        # Table Counts
        # ======================================================

        logger.info("=" * 80)
        logger.info("TABLE COUNTS")
        logger.info("=" * 80)

        logger.info(f"Fact Trade      : {fact_trade.count()}")
        logger.info(f"Dim Customer    : {dim_customer.count()}")
        logger.info(f"Dim Account     : {dim_account.count()}")
        logger.info(f"Dim Security    : {dim_security.count()}")
        logger.info(f"Reject Records  : {reject_df.count()}")

        # ======================================================
        # Show Sample Records
        # ======================================================

        logger.info("=" * 80)
        logger.info("FACT TRADE SAMPLE")
        logger.info("=" * 80)

        fact_trade.show(
            10,
            truncate=False
        )

        logger.info("=" * 80)
        logger.info("DIM CUSTOMER SAMPLE")
        logger.info("=" * 80)

        dim_customer.show(
            5,
            truncate=False
        )

        logger.info("=" * 80)
        logger.info("DIM ACCOUNT SAMPLE")
        logger.info("=" * 80)

        dim_account.show(
            5,
            truncate=False
        )

        logger.info("=" * 80)
        logger.info("DIM SECURITY SAMPLE")
        logger.info("=" * 80)

        dim_security.show(
            5,
            truncate=False
        )

        logger.info("=" * 80)
        logger.info("REJECT RECORD SAMPLE")
        logger.info("=" * 80)

        reject_df.show(
            5,
            truncate=False
        )

        # ======================================================
        # Write Fact & Dimension Tables
        # ======================================================

        logger.info("=" * 80)
        logger.info("WRITING PARQUET FILES")
        logger.info("=" * 80)

        write_all_tables(

            fact_trade=fact_trade,

            dim_customer=dim_customer,

            dim_account=dim_account,

            dim_security=dim_security,

            project_root=project_root

        )

        logger.info(
            "Fact & Dimension Tables Written Successfully"
        )

        RejectHandler.write_rejects(

            reject_df,

            str(
                project_root /
                "output" /
                "rejects"
            )

        )

        logger.info(
            "Reject Records Written Successfully"
        )

        logger.info("=" * 80)
        logger.info("Uploading Files to Google Cloud Storage")
        logger.info("=" * 80)

        storage.upload_output(project_root)

        logger.info(
            "Google Cloud Storage Upload Completed"
        )

        logger.info("=" * 80)
        logger.info("Loading BigQuery Tables")
        logger.info("=" * 80)

        loader.load_all_tables()

        logger.info(
            "BigQuery Loading Completed"
        )
        
        # ======================================================
        # Save Audit Report
        # ======================================================

        logger.info("=" * 80)
        logger.info("SAVING AUDIT REPORT")
        logger.info("=" * 80)

        audit.complete()

        audit.save(project_root)

        logger.info("Audit Report Generated Successfully")

        # ======================================================
        # ETL Completed
        # ======================================================

        logger.info("=" * 80)
        logger.info("FINANCIAL TRADE PLATFORM ETL COMPLETED SUCCESSFULLY")
        logger.info("=" * 80)

    except Exception as ex:

        logger.exception("ETL Job Failed")

        audit.failed()

        audit.save(project_root)

        raise

    finally:

        logger.info("=" * 80)
        logger.info("STOPPING SPARK SESSION")
        logger.info("=" * 80)

        spark.stop()

        logger.info("Spark Session Stopped Successfully")


# ==========================================================
# Driver
# ==========================================================

if __name__ == "__main__":

    main()