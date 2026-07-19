resource "google_composer_environment" "finance_composer" {

  name = "finance-composer"

  region = var.region

  config {

    software_config {

      image_version = "composer-3-airflow-2"

    }

    node_config {

      service_account = google_service_account.finance_sa.email

    }

  }

}