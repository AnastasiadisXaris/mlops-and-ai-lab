# mlops-api Helm Chart

Helm chart for the end-to-end MLOps API. The plain manifests live in
`devops/kubernetes/`; this chart parameterizes image, replicas,
resources and environment.

## Install (local kind cluster)

```bash
docker build -f devops/docker/Dockerfile.api -t mlops-api:latest .
kind load docker-image mlops-api:latest --name mlops-lab
helm install mlops-api devops/helm/mlops-api
kubectl rollout status deployment/mlops-api-mlops-api
kubectl port-forward svc/mlops-api-mlops-api 8000:8000
curl http://localhost:8000/health
```

## Configure

```bash
helm install mlops-api devops/helm/mlops-api \
  --set replicaCount=3 \
  --set image.tag=v1 \
  --set env.MLFLOW_TRACKING_URI=http://mlflow:5000
```

## Validate

```bash
helm lint devops/helm/mlops-api
helm template mlops-api devops/helm/mlops-api
```
