variable "network_name" {
  description = "Docker network for the MLOps stack"
  type        = string
  default     = "mlops-network"
}

variable "postgres_user" {
  description = "PostgreSQL user for MLflow metadata"
  type        = string
  default     = "mlflow"
}

variable "postgres_password" {
  description = "PostgreSQL password (override in terraform.tfvars, never commit real secrets)"
  type        = string
  default     = "mlflow"
  sensitive   = true
}

variable "postgres_db" {
  description = "PostgreSQL database for MLflow metadata"
  type        = string
  default     = "mlflow"
}

variable "postgres_port" {
  description = "Host port for PostgreSQL"
  type        = number
  default     = 5432
}

variable "mlflow_port" {
  description = "Host port for the MLflow UI"
  type        = number
  default     = 5000
}
