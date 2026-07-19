import json

from pathlib import Path

from datetime import datetime


# ==========================================================
# Incremental Loader
# ==========================================================

class IncrementalLoader:

    def __init__(self):

        self.project_root = Path(__file__).resolve().parent.parent

        self.audit_file = (
            self.project_root
            / "audit"
            / "audit.json"
        )

        self.trade_folder = (
            self.project_root
            / "data"
            / "sample"
            / "trades"
        )

    # ======================================================
    # Read Audit File
    # ======================================================

    def read_audit(self):

        if not self.audit_file.exists():

            return {
                "processed_files": []
            }

        with open(
            self.audit_file,
            "r"
        ) as f:

            return json.load(f)

    # ======================================================
    # Save Audit File
    # ======================================================

    def save_audit(
        self,
        audit_data
    ):

        with open(
            self.audit_file,
            "w"
        ) as f:

            json.dump(
                audit_data,
                f,
                indent=4
            )

    # ======================================================
    # Get Processed Files
    # ======================================================

    def get_processed_files(self):
        """
        Returns processed file names.
        """

        audit = self.read_audit()

        return audit.get(
            "processed_files",
            []
        )

    # ======================================================
    # Get All Trade Files
    # ======================================================

    def get_all_trade_files(self):
        """
        Returns all trade files.
        """

        return sorted(

            self.trade_folder.glob(
                "trades_*.csv"
            )

        )

    # ======================================================
    # Get New Trade Files
    # ======================================================

    def get_new_trade_files(self):
        """
        Returns only new trade files.
        """

        processed_files = self.get_processed_files()

        new_files = []

        for file in self.get_all_trade_files():

            if file.name not in processed_files:

                new_files.append(file)

        return new_files

    # ======================================================
    # Mark File Processed
    # ======================================================

    def mark_file_processed(
        self,
        file_name
    ):
        """
        Adds processed file into audit.json
        """

        audit = self.read_audit()

        processed_files = audit.get(
            "processed_files",
            []
        )

        if file_name not in processed_files:

            processed_files.append(
                file_name
            )

        audit["processed_files"] = processed_files

        audit["last_processed_file"] = file_name

        audit["last_run"] = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        self.save_audit(audit)

    # ======================================================
    # Reset Processed Files
    # ======================================================

    def reset_processed_files(self):
        """
        Clears processed files.
        Useful during testing.
        """

        audit = self.read_audit()

        audit["processed_files"] = []

        audit["last_processed_file"] = ""

        self.save_audit(audit)