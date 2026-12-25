# End-to-End MLOps Project

One small, complete pipeline that wires the lab's pieces together:

```
train.py ──► MLflow tracking ──► artifacts/model.joblib
                                        │
app.py (FastAPI) ◄──────────────────────┘
   ├── POST /predict
   └── GET  /metrics ──► Prometheus / Grafana

drift_check.py ──► PSI vs training reference (exit code gates pipelines)
```

## Run it

```bash
cd projects/end-to-end-mlops
pip install -r requirements.txt

python train.py            # trains, logs to MLflow, saves artifacts/
mlflow ui --port 5000      # inspect the run (optional)

uvicorn app:app --port 8000
curl http://localhost:8000/health
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [5.1, 3.5, 1.4, 0.2]}'
curl http://localhost:8000/metrics | head

python drift_check.py      # demo batch with shifted mean -> DRIFT, exit 1
python drift_check.py batch.csv   # check your own data
```

## Docker

```bash
docker build -t end-to-end-mlops .
docker run -p 8000:8000 end-to-end-mlops
```

The image trains the model at build time, so the API starts ready.

## Tests

```bash
pytest tests/ -v
```

Covers training, `/health`, `/predict` (including validation) and drift
detection on a shifted batch.

## What this demonstrates

- Reproducible training with pinned dependencies and saved artifacts
- Experiment tracking (params, metrics, model) in MLflow
- Model serving with input validation and Prometheus metrics
- Data drift monitoring (PSI) usable as a pipeline gate
- Containerized deployment and automated tests
