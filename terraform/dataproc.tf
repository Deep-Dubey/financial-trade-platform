resource "google_dataproc_cluster" "finance_cluster" {

  name = "finance-cluster"

  region = var.region

  graceful_decommission_timeout = "120s"

  cluster_config {

    master_config {

      num_instances = 1

      machine_type = "e2-standard-2"

      disk_config {

        boot_disk_type = "pd-standard"

        boot_disk_size_gb = 50

      }
    }

    worker_config {

      num_instances = 2

      machine_type = "e2-standard-2"

      disk_config {

        boot_disk_size_gb = 50

      }
    }

    gce_cluster_config {

      service_account = google_service_account.finance_sa.email

    }

  }

}