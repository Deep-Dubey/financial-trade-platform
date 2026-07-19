# ==========================================================
# BigQuery Dataset
# ==========================================================

resource "google_bigquery_dataset" "financial_trade" {

  dataset_id = var.dataset_name

  location = var.region

  description = "Financial Trade Platform Dataset"

  delete_contents_on_destroy = true
}

# ==========================================================
# Fact Trade Table
# ==========================================================

resource "google_bigquery_table" "fact_trade" {

  dataset_id = google_bigquery_dataset.financial_trade.dataset_id

  table_id = "fact_trade"

  deletion_protection = false

  schema = file("${path.module}/schemas/fact_trade.json")
}

# ==========================================================
# Customer Dimension
# ==========================================================

resource "google_bigquery_table" "dim_customer" {

  dataset_id = google_bigquery_dataset.financial_trade.dataset_id

  table_id = "dim_customer"

  deletion_protection = false

  schema = file("${path.module}/schemas/dim_customer.json")
}

# ==========================================================
# Account Dimension
# ==========================================================

resource "google_bigquery_table" "dim_account" {

  dataset_id = google_bigquery_dataset.financial_trade.dataset_id

  table_id = "dim_account"

  deletion_protection = false

  schema = file("${path.module}/schemas/dim_account.json")
}

# ==========================================================
# Security Dimension
# ==========================================================

resource "google_bigquery_table" "dim_security" {

  dataset_id = google_bigquery_dataset.financial_trade.dataset_id

  table_id = "dim_security"

  deletion_protection = false

  schema = file("${path.module}/schemas/dim_security.json")
}