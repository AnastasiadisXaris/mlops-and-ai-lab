# Terraform Example — Local MLOps Stack

Infrastructure as code for the local MLflow + PostgreSQL stack,
using the Docker provider. No cloud account or cost: everything
runs on your machine, mirroring `devops/docker/docker-compose.yml`
but declared as Terraform resources.

## Usage

```bash
cd devops/terraform
cp terraform.tfvars.example terraform.tfvars
terraform init
terraform plan
terraform apply
```

MLflow UI: http://localhost:5000

## Destroy

```bash
terraform destroy
```

## Notes

- State is local (`terraform.tfstate`) and git-ignored.
- Real secrets belong in `terraform.tfvars`, never in git.
- The same structure maps to a cloud provider later: replace the
  Docker resources with managed database / container services.
