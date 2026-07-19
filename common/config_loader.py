import json
from pathlib import Path


class ConfigLoader:

    @staticmethod
    def load(environment: str = "dev") -> dict:
        """
        Load configuration for the given environment.
        """

        project_root = Path(__file__).resolve().parent.parent

        config_file = (
            project_root
            / "config"
            / f"{environment}.json"
        )

        if not config_file.exists():
            raise FileNotFoundError(
                f"Configuration file not found: {config_file}"
            )

        with open(config_file, "r") as file:
            return json.load(file)

    @staticmethod
    def get(environment: str, key: str):
        """
        Get a top-level configuration value.
        """

        config = ConfigLoader.load(environment)

        return config.get(key)

    @staticmethod
    def get_input_path(environment: str, file_name: str):
        """
        Get input file path.
        """

        config = ConfigLoader.load(environment)

        return config["input"][file_name]

    @staticmethod
    def get_output_path(environment: str, table_name: str):
        """
        Get output folder path.
        """

        config = ConfigLoader.load(environment)

        return config["output"][table_name]