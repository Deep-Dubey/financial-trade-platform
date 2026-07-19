from pathlib import Path
import random
from datetime import datetime, timedelta

import pandas as pd

# ==========================================================
# Project Paths
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

CUSTOMER_FILE = (
    PROJECT_ROOT /
    "data" /
    "sample" /
    "customers" /
    "customers.csv"
)

ACCOUNT_FILE = (
    PROJECT_ROOT /
    "data" /
    "sample" /
    "accounts" /
    "accounts.csv"
)

SECURITY_FILE = (
    PROJECT_ROOT /
    "data" /
    "sample" /
    "securities" /
    "security_master.csv"
)

EXCHANGE_RATE_FILE = (
    PROJECT_ROOT /
    "data" /
    "sample" /
    "exchange_rates" /
    "exchange_rates.csv"
)

TRADE_FOLDER = (
    PROJECT_ROOT /
    "data" /
    "sample" /
    "trades"
)

TRADE_FOLDER.mkdir(
    parents=True,
    exist_ok=True
)

# ==========================================================
# Load Master Data
# ==========================================================

customers = pd.read_csv(CUSTOMER_FILE)

accounts = pd.read_csv(ACCOUNT_FILE)

securities = pd.read_csv(SECURITY_FILE)

exchange_rates = pd.read_csv(EXCHANGE_RATE_FILE)

print("Customers :", len(customers))
print("Accounts  :", len(accounts))
print("Securities:", len(securities))
print("Rates     :", len(exchange_rates))
# ==========================================================
# Build Lookup Structures
# ==========================================================

print("\nBuilding Lookup Structures...")

# ----------------------------------------------------------
# Account -> Customer Mapping
# ----------------------------------------------------------

account_lookup = {}

for _, row in accounts.iterrows():

    account_lookup[row["account_id"]] = {

        "customer_id": row["customer_id"],

        "account_type": row["account_type"],

        "status": row["status"]

    }

account_ids = list(account_lookup.keys())

# ----------------------------------------------------------
# Customer List
# ----------------------------------------------------------

customer_lookup = {}

for _, row in customers.iterrows():

    customer_lookup[row["customer_id"]] = {

        "first_name": row["first_name"],

        "last_name": row["last_name"],

        "city": row["city"],

        "country": row["country"],

        "kyc_status": row["kyc_status"]

    }

customer_ids = list(customer_lookup.keys())

# ----------------------------------------------------------
# Security List
# ----------------------------------------------------------

security_lookup = {}

for _, row in securities.iterrows():

    security_lookup[row["security"]] = {

        "company_name": row["company_name"],

        "sector": row["sector"]

    }

security_names = list(security_lookup.keys())

# ----------------------------------------------------------
# Security List
# ----------------------------------------------------------

security_lookup = {}

for _, row in securities.iterrows():

    security_lookup[row["security"]] = {

        "company_name": row["company_name"],

        "sector": row["sector"],

        "exchange": row["exchange"],

        "currency": row["currency"]

    }

security_names = list(security_lookup.keys())

# ----------------------------------------------------------
# Quantity Choices
# ----------------------------------------------------------

quantities = [

    10,

    25,

    50,

    75,

    100,

    150,

    200,

    250,

    500

]

print("Lookup Creation Completed")

print("Accounts Loaded :", len(account_ids))
print("Customers Loaded:", len(customer_ids))
print("Securities      :", len(security_names))
# ==========================================================
# Generate Trade File
# ==========================================================

def generate_trade_file(
    trade_date: datetime,
    total_records: int = 10000
):

    print(f"\nGenerating {total_records} trades for {trade_date.date()}")

    trades = []

    start_time = datetime(
        trade_date.year,
        trade_date.month,
        trade_date.day,
        9,
        15,
        0
    )

    end_time = datetime(
        trade_date.year,
        trade_date.month,
        trade_date.day,
        15,
        30,
        0
    )

    total_seconds = int(
        (end_time - start_time).total_seconds()
    )

    for i in range(1, total_records + 1):

        # --------------------------------------------------
        # Select Existing Account
        # --------------------------------------------------

        account_id = random.choice(account_ids)

        customer_id = account_lookup[
            account_id
        ]["customer_id"]

        # --------------------------------------------------
        # Select Existing Security
        # --------------------------------------------------

        security = random.choice(
            security_names
        )

        # --------------------------------------------------
        # Quantity
        # --------------------------------------------------

        quantity = random.choice(
            quantities
        )

        # --------------------------------------------------
        # Security
        # --------------------------------------------------

        security = random.choice(
            security_names
        )

        exchange = security_lookup[security]["exchange"]

        currency = security_lookup[security]["currency"]

        # --------------------------------------------------
        # Price
        # --------------------------------------------------

        price = round(
            random.uniform(
                50,
                5000
            ),
            2
        )

        # --------------------------------------------------
        # Timestamp
        # --------------------------------------------------

        random_seconds = random.randint(
            0,
            total_seconds
        )

        trade_timestamp = (
            start_time +
            timedelta(
                seconds=random_seconds
            )
        )

        # --------------------------------------------------
        # Trade ID
        # --------------------------------------------------

        trade_id = (
            f"TRD"
            f"{trade_date.strftime('%Y%m%d')}"
            f"{i:05d}"
        )

        # --------------------------------------------------
        # Append
        # --------------------------------------------------

        trades.append({

            "trade_id": trade_id,

            "account_id": account_id,

            "customer_id": customer_id,

            "security": security,

            "quantity": quantity,

            "price": price,

            "currency": currency,

            "exchange": exchange,

            "trade_timestamp":
                trade_timestamp.strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

        })

    return pd.DataFrame(trades)
# ==========================================================
# Generate Files
# ==========================================================

def save_trade_file(
    trade_date: datetime,
    total_records: int = 10000
):

    df = generate_trade_file(
        trade_date,
        total_records
    )

    file_name = (
        f"trades_{trade_date.strftime('%Y%m%d')}.csv"
    )

    output_file = TRADE_FOLDER / file_name

    df.to_csv(
        output_file,
        index=False
    )

    print("-" * 60)
    print(f"File Created : {output_file}")
    print(f"Records      : {len(df)}")
    print("-" * 60)

    print(df.head())

    return df


# ==========================================================
# Main
# ==========================================================

def main():

    print("=" * 80)
    print("FINANCIAL TRADE DATA GENERATOR")
    print("=" * 80)

    save_trade_file(
        datetime(2026, 7, 18),
        10000
    )

    save_trade_file(
        datetime(2026, 7, 19),
        10000
    )

    save_trade_file(
        datetime(2026, 7, 20),
        10000
    )

    print("\n")
    print("=" * 80)
    print("ALL TRADE FILES GENERATED SUCCESSFULLY")
    print("=" * 80)

    print("\nGenerated Files")

    for file in sorted(TRADE_FOLDER.glob("*.csv")):

        print(file.name)


# ==========================================================
# Driver
# ==========================================================

if __name__ == "__main__":

    main()