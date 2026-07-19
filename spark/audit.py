from datetime import datetime
import json
from pathlib import Path


class Audit:

    def __init__(self):

        self.audit = {}

        self.audit["job_name"] = "Financial Trade Platform"

        self.audit["status"] = "RUNNING"

        self.audit["start_time"] = str(datetime.now())

    def set_input_records(
        self,
        trades,
        customers,
        accounts,
        securities
    ):

        self.audit["trade_records"] = trades

        self.audit["customer_records"] = customers

        self.audit["account_records"] = accounts

        self.audit["security_records"] = securities

    def set_output_records(
        self,
        fact_trade,
        dim_customer,
        dim_account,
        dim_security
    ):

        self.audit["fact_trade"] = fact_trade

        self.audit["dim_customer"] = dim_customer

        self.audit["dim_account"] = dim_account

        self.audit["dim_security"] = dim_security

    def set_validation(
        self,
        validation_report
    ):

        self.audit["validation"] = validation_report

    def complete(self):

        self.audit["status"] = "SUCCESS"

        self.audit["end_time"] = str(datetime.now())

    def failed(self):

        self.audit["status"] = "FAILED"

        self.audit["end_time"] = str(datetime.now())

    def save(
        self,
        project_root
    ):

        audit_directory = project_root / "audit"

        audit_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            audit_directory / "audit.json",
            "w"
        ) as fp:

            json.dump(
                self.audit,
                fp,
                indent=4
            )