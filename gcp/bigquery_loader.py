from google.cloud import bigquery
from google.api_core.exceptions import NotFound
from pathlib import Path

from common.config_loader import ConfigLoader
from common.logger import Logger


logger = Logger.get_logger()


class BigQueryLoader:

    def __init__(self, environment="dev"):

        self.config = ConfigLoader.load(environment)

        self.client = bigquery.Client(
            project=self.config["project_id"]
        )

        self.project = self.config["project_id"]

        self.dataset = self.config["bigquery"]["dataset"]

        self.bucket = self.config["temp_bucket"]

    # ==========================================================
    # DATASET
    # ==========================================================

    def dataset_exists(self):

        dataset_id = f"{self.project}.{self.dataset}"

        try:

            self.client.get_dataset(dataset_id)

            logger.info(
                f"Dataset exists : {dataset_id}"
            )

            return True

        except NotFound:

            logger.warning(
                f"Dataset not found : {dataset_id}"
            )

            return False

    def create_dataset(self):

        dataset_id = f"{self.project}.{self.dataset}"

        if self.dataset_exists():

            return

        dataset = bigquery.Dataset(dataset_id)

        dataset.location = self.config["region"]

        self.client.create_dataset(dataset)

        logger.info(
            f"Dataset created : {dataset_id}"
        )

    # ==========================================================
    # TABLE
    # ==========================================================

    def table_exists(
        self,
        table_name
    ):

        table_id = (
            f"{self.project}."
            f"{self.dataset}."
            f"{table_name}"
        )

        try:

            self.client.get_table(table_id)

            logger.info(
                f"Table exists : {table_name}"
            )

            return True

        except NotFound:

            logger.warning(
                f"Table not found : {table_name}"
            )

            return False

    def delete_table(
        self,
        table_name
    ):

        table_id = (
            f"{self.project}."
            f"{self.dataset}."
            f"{table_name}"
        )

        self.client.delete_table(
            table_id,
            not_found_ok=True
        )

        logger.info(
            f"Deleted table : {table_name}"
        )

    def truncate_table(
        self,
        table_name
    ):

        query = f"""
        TRUNCATE TABLE
        `{self.project}.{self.dataset}.{table_name}`
        """

        self.client.query(query).result()

        logger.info(
            f"Truncated table : {table_name}"
        )
    # ==========================================================
    # LOAD PARQUET
    # ==========================================================

    def load_parquet(
        self,
        source_uri,
        table_name,
        write_disposition="WRITE_TRUNCATE"
    ):

        table_id = (
            f"{self.project}."
            f"{self.dataset}."
            f"{table_name}"
        )

        job_config = bigquery.LoadJobConfig(

            source_format=bigquery.SourceFormat.PARQUET,

            write_disposition=write_disposition,

            autodetect=True

        )

        logger.info("=" * 80)
        logger.info(f"Loading {table_name}")
        logger.info(f"Source : {source_uri}")
        logger.info("=" * 80)

        load_job = self.client.load_table_from_uri(

            source_uri,

            table_id,

            job_config=job_config

        )

        load_job.result()

        logger.info(
            f"{table_name} loaded successfully."
        )

    # ==========================================================
    # LOAD FACT TABLE
    # ==========================================================

    def load_fact_trade(self):

        source_uri = (
            f"gs://{self.bucket}/"
            f"{self.config['gcs']['fact_trade']}/*.parquet"
        )

        self.load_parquet(
            source_uri,
            self.config["bigquery"]["fact_trade_table"]
        )

    # ==========================================================
    # LOAD DIM CUSTOMER
    # ==========================================================

    def load_dim_customer(self):

        source_uri = (
            f"gs://{self.bucket}/"
            f"{self.config['gcs']['dim_customer']}/*.parquet"
        )

        self.load_parquet(
            source_uri,
            self.config["bigquery"]["dim_customer_table"]
        )

    # ==========================================================
    # LOAD DIM ACCOUNT
    # ==========================================================

    def load_dim_account(self):

        source_uri = (
            f"gs://{self.bucket}/"
            f"{self.config['gcs']['dim_account']}/*.parquet"
        )

        self.load_parquet(
            source_uri,
            self.config["bigquery"]["dim_account_table"]
        )

    # ==========================================================
    # LOAD DIM SECURITY
    # ==========================================================

    def load_dim_security(self):

        source_uri = (
            f"gs://{self.bucket}/"
            f"{self.config['gcs']['dim_security']}/*.parquet"
        )

        self.load_parquet(
            source_uri,
            self.config["bigquery"]["dim_security_table"]
        )

    # ==========================================================
    # LOAD REJECT TABLE
    # ==========================================================

    def load_rejects(self):

        source_uri = (
            f"gs://{self.bucket}/"
            f"{self.config['gcs']['rejects']}/*.parquet"
        )

        self.load_parquet(
            source_uri,
            "rejects"
        )
    # ==========================================================
    # EXECUTE SQL
    # ==========================================================

    def execute_query(
        self,
        query
    ):

        logger.info("=" * 80)
        logger.info("Executing BigQuery SQL")
        logger.info("=" * 80)

        job = self.client.query(query)

        result = job.result()

        logger.info("Query executed successfully")

        return result

    # ==========================================================
    # GET TABLE COUNT
    # ==========================================================

    def get_table_count(
        self,
        table_name
    ):

        query = f"""
        SELECT COUNT(*) AS total_records
        FROM `{self.project}.{self.dataset}.{table_name}`
        """

        result = self.execute_query(query)

        for row in result:
            return row.total_records

    # ==========================================================
    # LIST TABLES
    # ==========================================================

    def list_tables(self):

        dataset_id = (
            f"{self.project}.{self.dataset}"
        )

        tables = self.client.list_tables(dataset_id)

        table_list = []

        logger.info("=" * 80)
        logger.info("BigQuery Tables")
        logger.info("=" * 80)

        for table in tables:

            logger.info(table.table_id)

            table_list.append(table.table_id)

        return table_list

    # ==========================================================
    # SHOW TABLE SCHEMA
    # ==========================================================

    def show_table_schema(
        self,
        table_name
    ):

        table_id = (
            f"{self.project}."
            f"{self.dataset}."
            f"{table_name}"
        )

        table = self.client.get_table(table_id)

        logger.info("=" * 80)
        logger.info(f"Schema : {table_name}")
        logger.info("=" * 80)

        for field in table.schema:

            logger.info(
                f"{field.name:25}"
                f"{field.field_type:15}"
                f"{field.mode}"
            )

    # ==========================================================
    # DROP TABLE
    # ==========================================================

    def drop_table(
        self,
        table_name
    ):

        table_id = (
            f"{self.project}."
            f"{self.dataset}."
            f"{table_name}"
        )

        self.client.delete_table(
            table_id,
            not_found_ok=True
        )

        logger.info(
            f"Dropped table : {table_name}"
        )

    # ==========================================================
    # DROP DATASET
    # ==========================================================

    def drop_dataset(self):

        dataset_id = (
            f"{self.project}."
            f"{self.dataset}"
        )

        self.client.delete_dataset(

            dataset_id,

            delete_contents=True,

            not_found_ok=True

        )

        logger.info(
            f"Dropped dataset : {self.dataset}"
        )
    # ==========================================================
    # LOAD ALL TABLES
    # ==========================================================

    def load_all_tables(self):

        logger.info("=" * 80)
        logger.info("BIGQUERY DATA LOAD STARTED")
        logger.info("=" * 80)

        self.create_dataset()

        self.load_fact_trade()

        self.load_dim_customer()

        self.load_dim_account()

        self.load_dim_security()

        self.load_rejects()

        logger.info("=" * 80)
        logger.info("ALL TABLES LOADED SUCCESSFULLY")
        logger.info("=" * 80)

        logger.info(
            f"Fact Trade     : {self.get_table_count(self.config['bigquery']['fact_trade_table'])}"
        )

        logger.info(
            f"Dim Customer   : {self.get_table_count(self.config['bigquery']['dim_customer_table'])}"
        )

        logger.info(
            f"Dim Account    : {self.get_table_count(self.config['bigquery']['dim_account_table'])}"
        )

        logger.info(
            f"Dim Security   : {self.get_table_count(self.config['bigquery']['dim_security_table'])}"
        )

        logger.info(
            f"Reject Records : {self.get_table_count('rejects')}"
        )


# ==========================================================
# MAIN
# ==========================================================

def main():

    logger.info("=" * 80)
    logger.info("BIGQUERY LOADER")
    logger.info("=" * 80)

    try:

        loader = BigQueryLoader("dev")

        loader.load_all_tables()

        logger.info("=" * 80)
        logger.info("BIGQUERY LOAD COMPLETED")
        logger.info("=" * 80)

    except Exception as ex:

        logger.exception("BigQuery Loading Failed")

        raise


# ==========================================================
# DRIVER
# ==========================================================

if __name__ == "__main__":

    main()