output "mlflow_url" {
  description = "MLflow tracking UI"
  value       = "http://localhost:${var.mlflow_port}"
}

output "postgres_connection" {
  description = "PostgreSQL connection string (without password)"
  value       = "postgresql://${var.postgres_user}@localhost:${var.postgres_port}/${var.postgres_db}"
}
