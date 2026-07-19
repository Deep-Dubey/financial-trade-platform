import logging
from pathlib import Path


class Logger:

    _logger = None

    @staticmethod
    def get_logger():

        if Logger._logger is not None:
            return Logger._logger

        project_root = Path(__file__).resolve().parent.parent

        log_directory = project_root / "logs"

        log_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        log_file = log_directory / "etl.log"

        logger = logging.getLogger(
            "FinancialTradePlatform"
        )

        logger.setLevel(logging.INFO)

        if not logger.handlers:

            formatter = logging.Formatter(

                "%(asctime)s | %(levelname)s | %(message)s"

            )

            file_handler = logging.FileHandler(
                log_file
            )

            file_handler.setFormatter(
                formatter
            )

            console_handler = logging.StreamHandler()

            console_handler.setFormatter(
                formatter
            )

            logger.addHandler(file_handler)

            logger.addHandler(console_handler)

        Logger._logger = logger

        return logger