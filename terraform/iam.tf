# ==========================================================
# Service Account
# ==========================================================

resource "google_service_account" "finance_sa" {

  account_id = "finance-platform-sa"

  display_name = "Financial Trade Platform Service Account"
}

# ==========================================================
# Storage Admin
# ==========================================================

resource "google_project_iam_member" "storage_admin" {

  project = var.project_id

  role = "roles/storage.admin"

  member = "serviceAccount:${google_service_account.finance_sa.email}"
}

# ==========================================================
# BigQuery Admin
# ==========================================================

resource "google_project_iam_member" "bigquery_admin" {

  project = var.project_id

  role = "roles/bigquery.admin"

  member = "serviceAccount:${google_service_account.finance_sa.email}"
}

# ==========================================================
# Dataproc Editor
# ==========================================================

resource "google_project_iam_member" "dataproc_editor" {

  project = var.project_id

  role = "roles/dataproc.editor"

  member = "serviceAccount:${google_service_account.finance_sa.email}"
}

# ==========================================================
# Composer User
# ==========================================================

resource "google_project_iam_member" "composer_user" {

  project = var.project_id

  role = "roles/composer.user"

  member = "serviceAccount:${google_service_account.finance_sa.email}"
}