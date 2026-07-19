# Financial Trade Platform

![Python](https://img.shields.io/badge/Python-3.11-blue)
![PySpark](https://img.shields.io/badge/PySpark-3.5-orange)
![Terraform](https://img.shields.io/badge/Terraform-1.15-purple)
![Airflow](https://img.shields.io/badge/Airflow-2.x-red)
![BigQuery](https://img.shields.io/badge/BigQuery-GCP-blue)
![GCS](https://img.shields.io/badge/GCS-Google-green)

## Overview

Financial Trade Platform is an end-to-end batch data engineering project for ingesting trade data, validating business rules, transforming records into an analytics-ready star schema, storing parquet outputs, uploading them to Google Cloud Storage, and loading them into BigQuery for downstream reporting.

The project combines local and cloud-oriented components:

- PySpark for ETL and star-schema generation
- Apache Airflow for orchestration
- Google Cloud Storage for staging parquet outputs
- BigQuery for the analytical warehouse
- Terraform for infrastructure provisioning
- GitHub Actions for CI/CD workflow automation

## Architecture

```mermaid
flowchart LR
	A[CSV Source Files<br/>trades, customers, accounts,<br/>securities, exchange rates] --> B[PySpark ETL]
	B --> C[Validation Rules]
	C --> D[Reject Records]
	C --> E[Valid Trades]
	E --> F[Transformations<br/>date fields, trade amount,<br/>currency conversion]
	F --> G[Star Schema Build]
	G --> H[Local Parquet Output<br/>fact_trade, dim_customer,<br/>dim_account, dim_security, rejects]
	H --> I[Google Cloud Storage]
	I --> J[BigQuery Tables]
	J --> K[SQL Views / Reporting Layer]
	L[Airflow DAG] --> B
	M[Terraform] --> I
	M --> J
	M --> N[Composer / Dataproc / IAM]
	O[GitHub Actions] --> M
	O --> L
	O --> B
```

## End-to-End Flow

1. Source CSV files are read from the local sample data folders configured in `config/dev.json`.
2. Spark loads trade, customer, account, security, and exchange-rate datasets.
3. Validation rules identify bad records such as null IDs, duplicates, invalid currencies, invalid exchanges, and broken foreign-key relationships.
4. Reject records are generated separately for observability and data-quality tracking.
5. Valid trades are enriched with derived columns like `trade_date`, `trade_year`, `trade_month`, `trade_amount`, `processing_timestamp`, and `batch_id`.
6. Exchange rates are joined to convert trade amounts into INR.
7. The pipeline builds a warehouse-ready star schema with one fact table and three dimensions.
8. Outputs are written as parquet into the `output/` folder.
9. Parquet files are uploaded to Google Cloud Storage.
10. BigQuery loads the parquet objects into warehouse tables.
11. SQL views provide analytical summaries such as daily totals, top customers, top securities, exchange summary, and monthly summary.

## Core Components

### Spark ETL Layer

The main job lives in `spark/trade_processing.py` and coordinates the complete ETL lifecycle:

- load configuration
- create Spark session
- read source datasets
- execute validations
- build reject records
- transform valid trades
- build fact and dimension tables
- write parquet outputs
- upload to GCS
- load BigQuery tables
- save audit details

Supporting Spark modules:

- `spark/reader.py`: reads input files into Spark DataFrames
- `spark/validation.py`: validation rules and valid-record filtering
- `spark/transformations.py`: derived columns, joins, and schema-building logic
- `spark/writer.py`: parquet writing, including Windows-safe handling for local runs
- `spark/common.py`: Spark session creation and Windows Hadoop environment setup
- `spark/rejects.py`: reject record generation and reject output writing
- `spark/incremental.py`: tracks processed trade files for incremental-style processing support
- `spark/audit.py`: audit metadata generation

### Data Quality Layer

The validation stage checks for:

- null trade IDs
- duplicate trade IDs
- negative prices
- invalid quantities
- invalid currencies
- invalid exchanges
- invalid customer IDs
- invalid account IDs
- invalid security IDs
- future-dated trades
- zero or negative trade amounts
- high-value trade counts for monitoring

Bad records are separated into a reject dataset instead of silently dropping them.

### Warehouse Model

The project builds a star schema with the following analytical tables:

- `fact_trade`
- `dim_customer`
- `dim_account`
- `dim_security`
- `rejects`

The SQL DDL in `sql/create_tables.sql` defines the warehouse model. `fact_trade` is partitioned by `trade_date` and clustered by `customer_id` and `security` for efficient analytics.

### Reporting Layer

The SQL views in `sql/views.sql` provide ready-to-query summaries, including:

- daily trade summary
- customer summary
- account summary
- security summary
- exchange summary
- currency summary
- monthly summary
- high-value trades
- top customers
- top securities
- city summary

### Airflow Orchestration

The DAG in `dags/trade_pipeline.py` orchestrates the batch workflow. It:

- starts the workflow
- runs the Spark ETL job with `python -m spark.trade_processing`
- validates that the output folder exists
- supports retry behavior through DAG default arguments

This gives the project a schedulable orchestration layer that can be moved into Composer or another Airflow environment.

### Google Cloud Integration

The cloud integration layer consists of:

- `gcp/storage.py`: uploads parquet output folders to GCS
- `gcp/bigquery_loader.py`: loads parquet files from GCS into BigQuery tables

The upload step filters out local Spark metadata files such as `.crc` and `_SUCCESS` so BigQuery only reads actual parquet data files.

### Terraform Infrastructure

Infrastructure is defined under `terraform/`.

Key Terraform modules/files:

- `provider.tf`: provider configuration
- `variables.tf`: reusable input variables
- `storage.tf`: GCS buckets for raw data, DAGs, Spark jobs, logs, and temp parquet staging
- `bigquery.tf`: BigQuery dataset and tables using JSON schemas from `terraform/schemas/`
- `composer.tf`: Composer-related resources
- `dataproc.tf`: Dataproc-related resources
- `iam.tf`: access and role bindings
- `outputs.tf`: Terraform outputs

The `terraform/schemas/` folder stores BigQuery table schemas for:

- `fact_trade.json`
- `dim_customer.json`
- `dim_account.json`
- `dim_security.json`

### CI/CD

The GitHub Actions workflow in `.github/workflows/deploy.yml` currently runs:

- Python dependency installation
- `pytest tests/`
- `terraform init -backend=false`
- `terraform validate`
- placeholder DAG upload step
- placeholder Spark job upload step
- final deployment stage

This provides a clean base for extending automated deployment to Composer, GCS, Dataproc, or other GCP services.

## Repository Structure

```text
financial-trade-platform/
├── common/                 # shared config, constants, exceptions, logging
├── config/                 # environment-specific JSON config
├── dags/                   # Airflow DAGs and helpers
├── data/                   # raw, processed, archive, and sample datasets
├── gcp/                    # GCS and BigQuery integration code
├── scripts/                # operational helper scripts
├── spark/                  # Spark ETL, validation, transformation, writer logic
├── sql/                    # warehouse DDL and analytical views
├── terraform/              # GCP infrastructure as code
├── tests/                  # test suite
├── requirements.txt        # Python dependencies
└── README.md               # project documentation
```

## Configuration

Environment settings are stored in `config/dev.json`, `config/qa.json`, and `config/prod.json`.

Configuration covers:

- GCP project and region
- bucket names
- BigQuery dataset and table names
- local input and output paths
- Spark runtime settings
- Airflow DAG metadata
- Dataproc metadata

This keeps the pipeline portable across environments without changing application code.

Use masked placeholders in documentation instead of real cloud values. Example:

```json
{
	"project_id": "XXXXXXX",
	"region": "XXXXXXX",
	"raw_bucket": "XXXXXXX",
	"spark_bucket": "XXXXXXX",
	"dag_bucket": "XXXXXXX",
	"temp_bucket": "XXXXXXX",
	"logs_bucket": "XXXXXXX",
	"composer_service_account": "XXXXXXX",
	"dataproc_service_account": "XXXXXXX",
	"dataset": "XXXXXXX"
}
```

## Local Execution

### Prerequisites

- Python 3.11+
- Java installed for Spark
- PySpark dependencies from `requirements.txt`
- On Windows, Hadoop `winutils.exe` available and `HADOOP_HOME` set for local Spark file operations
- GCP credentials configured if you want to upload to GCS or load BigQuery

### Install

```bash
pip install -r requirements.txt
```

### Run the ETL Locally

```bash
python -m spark.trade_processing
```

The job performs the full pipeline and writes parquet outputs to:

- `output/fact_trade`
- `output/dim_customer`
- `output/dim_account`
- `output/dim_security`
- `output/rejects`

## Infrastructure Deployment

To provision infrastructure with Terraform:

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

Provisioned assets include:

- BigQuery dataset and tables
- GCS buckets
- IAM bindings
- Composer resources
- Dataproc resources

## Orchestration and Deployment Model

The intended deployment model is:

1. Terraform provisions cloud infrastructure.
2. GitHub Actions validates code and infrastructure on push or pull request.
3. DAGs and Spark jobs are uploaded to their target cloud locations.
4. Airflow triggers the Spark ETL on schedule.
5. Spark writes and stages analytics-ready parquet data.
6. BigQuery becomes the serving layer for dashboards and SQL analysis.

## Testing

The repository includes a `tests/` directory and GitHub Actions already executes `pytest` during CI. Terraform validation is also part of the workflow.

Current test coverage scaffolding exists for:

- Spark
- validation
- Airflow

This is a good base for expanding unit, integration, and data-quality regression tests.

## Why This Project Matters

This project demonstrates a practical modern data platform pattern:

- batch ingestion from operational files
- validation and reject handling
- scalable Spark transformations
- warehouse modeling with fact and dimension tables
- cloud object storage staging
- BigQuery analytical serving
- Airflow orchestration
- Terraform-based infrastructure management
- CI/CD automation

It is suitable as a portfolio project, a data engineering reference implementation, or a starting point for a production-style financial analytics pipeline.