from pathlib import Path
from google.cloud import storage

from common.config_loader import ConfigLoader
from common.logger import Logger


logger = Logger.get_logger()


class StorageManager:

    def __init__(self, environment="dev"):

        self.config = ConfigLoader.load(environment)

        self.bucket_name = self.config["temp_bucket"]

        self.client = storage.Client(
            project=self.config["project_id"]
    )

        self.bucket = self.client.bucket(self.bucket_name)

    def upload_directory(
        self,
        local_directory,
        gcs_directory
    ):

        local_directory = Path(local_directory)

        if not local_directory.exists():

            logger.warning(
                f"Directory does not exist : {local_directory}"
            )

            return

        for file in local_directory.rglob("*"):

            if file.is_file():

                # Ignore local metadata files that are not table data.
                if (
                    file.name.startswith(".")
                    or file.name.endswith(".crc")
                    or file.name == "_SUCCESS"
                ):
                    continue

                blob = self.bucket.blob(
                    f"{gcs_directory}/{file.relative_to(local_directory)}"
                )

                blob.upload_from_filename(str(file))

                logger.info(
                    f"Uploaded {file.name}"
                )

    def upload_output(self, project_root):

        output = self.config["output"]

        gcs = self.config["gcs"]

        self.upload_directory(
            project_root / output["fact_trade"],
            gcs["fact_trade"]
        )

        self.upload_directory(
            project_root / output["dim_customer"],
            gcs["dim_customer"]
        )

        self.upload_directory(
            project_root / output["dim_account"],
            gcs["dim_account"]
        )

        self.upload_directory(
            project_root / output["dim_security"],
            gcs["dim_security"]
        )

        self.upload_directory(
            project_root / output["rejects"],
            gcs["rejects"]
        )

        logger.info("All output uploaded to GCS successfully.")