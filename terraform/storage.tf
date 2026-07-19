# ==========================================================
# Google Cloud Storage Buckets
# ==========================================================

resource "google_storage_bucket" "raw_data" {

  name          = "finance-raw-data-${var.project_id}"
  location      = var.region
  storage_class = "STANDARD"

  uniform_bucket_level_access = true

  force_destroy = true
}

resource "google_storage_bucket" "airflow_dags" {

  name          = "finance-airflow-dags-${var.project_id}"
  location      = var.region
  storage_class = "STANDARD"

  uniform_bucket_level_access = true

  force_destroy = true
}

resource "google_storage_bucket" "spark_jobs" {

  name          = "finance-spark-jobs-${var.project_id}"
  location      = var.region
  storage_class = "STANDARD"

  uniform_bucket_level_access = true

  force_destroy = true
}

resource "google_storage_bucket" "logs" {

  name          = "finance-logs-${var.project_id}"
  location      = var.region
  storage_class = "STANDARD"

  uniform_bucket_level_access = true

  force_destroy = true
}

resource "google_storage_bucket" "temp" {

  name          = "finance-temp-${var.project_id}"
  location      = var.region
  storage_class = "STANDARD"

  uniform_bucket_level_access = true

  force_destroy = true
}