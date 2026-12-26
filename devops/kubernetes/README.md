# Kubernetes Deployment

Manifests for the end-to-end MLOps API (`projects/end-to-end-mlops`),
served by the image built from `devops/docker/Dockerfile.api`.

## Local cluster (kind)

```bash
docker build -f devops/docker/Dockerfile.api -t mlops-api:latest .
kind create cluster --name mlops-lab
kind load docker-image mlops-api:latest --name mlops-lab
kubectl apply -k devops/kubernetes/
kubectl rollout status deployment/mlops-api
kubectl port-forward svc/mlops-api 8000:8000
curl http://localhost:8000/health
```

## What is included

- `deployment.yaml` — 2 replicas, resource requests/limits,
  readiness and liveness probes on `/health`
- `service.yaml` — ClusterIP service on port 8000
- `kustomization.yaml` — apply everything with `kubectl apply -k`

## Notes

- `imagePullPolicy: IfNotPresent` lets kind/minikube use the locally
  loaded image without a registry.
- `MLFLOW_TRACKING_URI` points to an in-cluster MLflow service;
  adjust or remove it if you do not run one.
- For a real cluster, push the image to a registry and update
  `image:` in `deployment.yaml`.
