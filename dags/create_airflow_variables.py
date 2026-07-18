from airflow.models import Variable

from common.config_loader import ConfigLoader
from common.constants import REQUIRED_CONFIG_KEYS
from common.exceptions import ConfigurationError
from common.logger import get_logger

logger = get_logger(__name__)


def sync_airflow_variables(environment="dev"):

    config = ConfigLoader.load(environment)

    for key in REQUIRED_CONFIG_KEYS:

        if key not in config:
            raise ConfigurationError(
                f"{key} missing from configuration."
            )

    logger.info("Creating Airflow Variables...")

    for key, value in config.items():

        Variable.set(
            key,
            value
        )

        logger.info(f"{key} created.")

    logger.info("All Airflow Variables are synchronized.")


if __name__ == "__main__":

    sync_airflow_variables()