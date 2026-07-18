import json
from pathlib import Path


class ConfigLoader:
    """
    Loads environment-specific configuration.

    Supported environments:
    - dev
    - qa
    - prod
    """

    @staticmethod
    def load(environment: str = "dev") -> dict:
        """
        Load configuration from JSON.

        Parameters
        ----------
        environment : str
            Environment name (dev, qa, prod)

        Returns
        -------
        dict
            Configuration dictionary
        """

        root_dir = Path(__file__).resolve().parent.parent

        config_file = root_dir / "config" / f"{environment}.json"

        if not config_file.exists():
            raise FileNotFoundError(
                f"Configuration file not found: {config_file}"
            )

        with open(config_file, "r", encoding="utf-8") as file:
            return json.load(file)