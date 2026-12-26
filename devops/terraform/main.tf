terraform {
  required_version = ">= 1.5"
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

resource "docker_network" "mlops" {
  name = var.network_name
}

resource "docker_image" "mlflow" {
  name         = "ghcr.io/mlflow/mlflow:v2.14.1"
  keep_locally = true
}

resource "docker_image" "postgres" {
  name         = "postgres:16-alpine"
  keep_locally = true
}

resource "docker_volume" "postgres_data" {
  name = "mlops-postgres-data"
}

resource "docker_container" "postgres" {
  name  = "mlops-postgres"
  image = docker_image.postgres.image_id

  env = [
    "POSTGRES_USER=${var.postgres_user}",
    "POSTGRES_PASSWORD=${var.postgres_password}",
    "POSTGRES_DB=${var.postgres_db}",
  ]

  ports {
    internal = 5432
    external = var.postgres_port
  }

  volumes {
    volume_name    = docker_volume.postgres_data.name
    container_path = "/var/lib/postgresql/data"
  }

  networks_advanced {
    name = docker_network.mlops.name
  }
}

resource "docker_container" "mlflow" {
  name  = "mlops-mlflow"
  image = docker_image.mlflow.image_id

  command = [
    "mlflow", "server",
    "--host", "0.0.0.0",
    "--port", "5000",
    "--backend-store-uri",
    "postgresql://${var.postgres_user}:${var.postgres_password}@mlops-postgres:5432/${var.postgres_db}",
  ]

  ports {
    internal = 5000
    external = var.mlflow_port
  }

  networks_advanced {
    name = docker_network.mlops.name
  }

  depends_on = [docker_container.postgres]
}
