# 🚀 Financial Trade Processing Platform

> **Production-Ready Financial Data Engineering Platform using PySpark, Apache Airflow, Google Cloud Platform (GCS, BigQuery, Dataproc, Composer), Terraform, and CI/CD**

---

![Python](https://img.shields.io/badge/Python-3.11-blue)
![PySpark](https://img.shields.io/badge/PySpark-3.5-orange)
![Apache Airflow](https://img.shields.io/badge/Airflow-2.x-red)
![Google Cloud](https://img.shields.io/badge/Google%20Cloud-GCP-blue)
![BigQuery](https://img.shields.io/badge/BigQuery-Google-blue)
![Terraform](https://img.shields.io/badge/Terraform-1.15-purple)
![GitHub Actions](https://img.shields.io/badge/GitHub-Actions-black)

---

# 📌 Project Overview

The **Financial Trade Processing Platform** is an enterprise-grade Data Engineering project that simulates a real-world financial trading system.

The platform ingests raw trade files, validates business rules, performs data transformations, builds a Star Schema, stores curated datasets in Google Cloud Storage, loads analytics-ready tables into BigQuery, and orchestrates the complete workflow using Apache Airflow.

This project demonstrates production-grade Data Engineering practices commonly used in investment banks and financial institutions.

---

# 🎯 Objectives

✔ Process financial trade data

✔ Validate business rules

✔ Reject invalid records

✔ Build Star Schema

✔ Generate audit reports

✔ Store Parquet files

✔ Load BigQuery

✔ Orchestrate ETL using Airflow

✔ Infrastructure as Code using Terraform

✔ CI/CD using GitHub Actions

---

# 🏗 System Architecture

![Architecture](docs/architecture.png)

OR

```
                    +--------------------+
                    | Trade CSV Files    |
                    +---------+----------+
                              |
                              |
                     PySpark ETL Pipeline
                              |
          +-------------------+------------------+
          |                                      |
          |                                      |
     Data Validation                     Reject Handling
          |                                      |
          +-------------------+------------------+
                              |
                     Data Transformation
                              |
                      Star Schema Builder
                              |
            +-----------------+----------------+
            |                                  |
            |                                  |
        Dimension Tables                  Fact Table
            |                                  |
            +-----------------+----------------+
                              |
                        Parquet Files
                              |
                     Google Cloud Storage
                              |
                          BigQuery
                              |
                     Looker Studio / Power BI
                              |
                         Business Dashboard

```

---

# ⚙ Technology Stack

| Category | Technologies |
|-----------|--------------|
| Language | Python |
| Processing | PySpark |
| Workflow | Apache Airflow |
| Cloud | Google Cloud Platform |
| Storage | Google Cloud Storage |
| Warehouse | BigQuery |
| Cluster | Dataproc |
| Orchestration | Composer |
| Infrastructure | Terraform |
| Version Control | Git |
| CI/CD | GitHub Actions |

---

# 📂 Project Structure

```text
financial-trade-platform/

├── audit/
├── common/
├── config/
├── dags/
├── data/
├── docs/
├── gcp/
├── logs/
├── scripts/
├── spark/
├── sql/
├── terraform/
├── tests/
├── README.md
├── requirements.txt
└── .gitignore
```

---

# 🔄 ETL Workflow

```
Trade CSV Files

        │

        ▼

PySpark Reader

        │

        ▼

Data Validation

        │

        ▼

Reject Handling

        │

        ▼

Transformation

        │

        ▼

Star Schema

        │

        ▼

Parquet

        │

        ▼

Google Cloud Storage

        │

        ▼

BigQuery

        │

        ▼

Dashboard
```

---

# 📊 Data Model

## Fact Table

- Fact Trade

## Dimension Tables

- Customer
- Account
- Security

---

# ✔ Data Validation Rules

- Null Trade ID
- Duplicate Trade ID
- Invalid Customer
- Invalid Account
- Invalid Security
- Negative Price
- Invalid Quantity
- Invalid Currency
- Invalid Exchange
- Future Trade Validation
- High Value Trade Detection
- Null Dimension Validation

---

# 📦 Generated Outputs

```
output/

fact_trade/

dim_customer/

dim_account/

dim_security/

rejects/

audit/
```

---

# ☁ Google Cloud Components

✔ Google Cloud Storage

✔ BigQuery

✔ Dataproc

✔ Cloud Composer

✔ IAM

---

# 🔥 Terraform Infrastructure

Terraform provisions

- Storage Buckets
- BigQuery Dataset
- Dataproc Cluster
- Cloud Composer
- IAM Roles

```
terraform/

provider.tf

storage.tf

bigquery.tf

dataproc.tf

composer.tf

iam.tf

outputs.tf
```

---

# 🚀 Airflow DAG

```
Start

↓

Run Spark Job

↓

Validation

↓

Transformation

↓

Load BigQuery

↓

Audit

↓

End
```

---

# 📈 BigQuery Views

- Daily Trade Summary
- Customer Summary
- Security Summary
- Exchange Summary
- Currency Summary
- High Value Trades
- Monthly Summary
- Top Customers
- Top Securities
- Reject Summary

---

# 📷 Screenshots

## Architecture

XXX

---

## Airflow DAG

XXX

---

## BigQuery Tables

XXX

---

## GCS Buckets

XXX

---

## Dashboard

XXX

---

# 📊 Dashboard

Built using

- Looker Studio

OR

- Power BI

Dashboard contains

✔ Daily Trades

✔ High Value Trades

✔ Trade Volume

✔ Exchange Distribution

✔ Currency Distribution

✔ Customer Analytics

✔ Security Analytics

---

# 🧪 Unit Testing

```
pytest tests/
```

Test Coverage

✔ Validation

✔ Transformation

✔ Reader

✔ Writer

✔ BigQuery Loader

---

# 🚀 Running Project

## Clone

```bash
git clone XXX

cd financial-trade-platform
```

---

## Install

```bash
pip install -r requirements.txt
```

---

## Generate Sample Data

```bash
python scripts/generate_trade_data.py
```

---

## Execute ETL

```bash
python -m spark.trade_processing
```

---

## Run Airflow

```bash
airflow standalone
```

---

## Terraform

```bash
terraform init

terraform validate

terraform plan

terraform apply
```

---

# 🔥 Future Enhancements

- Kafka Streaming
- CDC Pipeline
- Delta Lake
- Apache Iceberg
- dbt
- Data Quality Framework
- Great Expectations
- Spark Structured Streaming
- Kubernetes
- Monitoring using Prometheus
- Grafana

---

# 👨‍💻 Author

**XXX**

GitHub

XXX

LinkedIn

XXX

Portfolio

XXX

Email

XXX

---

# ⭐ If you found this project useful

Please consider giving it a ⭐ on GitHub.
