output "raw_bucket" {

  value = google_storage_bucket.raw_data.name

}

output "spark_bucket" {

  value = google_storage_bucket.spark_jobs.name

}

output "logs_bucket" {

  value = google_storage_bucket.logs.name

}

output "temp_bucket" {

  value = google_storage_bucket.temp.name

}

output "dag_bucket" {

  value = google_storage_bucket.airflow_dags.name

}

output "dataset_name" {

  value = google_bigquery_dataset.financial_trade.dataset_id

}

output "service_account" {

  value = google_service_account.finance_sa.email

}

output "dataproc_cluster" {

  value = google_dataproc_cluster.finance_cluster.name

}

output "composer_name" {

  value = google_composer_environment.finance_composer.name

}