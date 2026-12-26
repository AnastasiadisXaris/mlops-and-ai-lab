"""Serve the trained model with FastAPI and expose Prometheus metrics.

Usage:
    python train.py                 # first, to create artifacts/
    uvicorn app:app --port 8000

Endpoints:
    GET  /health     liveness check
    GET  /model-info model metadata and training metrics
    POST /predict    {"features": [5.1, 3.5, 1.4, 0.2]}
    GET  /metrics    Prometheus metrics (scrape target)
"""

from __future__ import annotations

import json
import time
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from prometheus_client import Counter, Histogram, make_asgi_app
from pydantic import BaseModel, Field

ARTIFACTS = Path(__file__).parent / "artifacts"
FEATURE_NAMES = [
    "sepal length (cm)",
    "sepal width (cm)",
    "petal length (cm)",
    "petal width (cm)",
]
CLASS_NAMES = ["setosa", "versicolor", "virginica"]

app = FastAPI(title="End-to-End MLOps — Iris Classifier")
app.mount("/metrics", make_asgi_app())

PREDICTIONS = Counter("predictions_total", "Predictions served", ["class_name"])
LATENCY = Histogram("prediction_latency_seconds", "Prediction latency")

_model = None
_metrics: dict = {}


def load_model():
    global _model, _metrics
    model_path = ARTIFACTS / "model.joblib"
    if not model_path.exists():
        raise HTTPException(503, "Model not trained yet — run: python train.py")
    if _model is None:
        _model = joblib.load(model_path)
        metrics_path = ARTIFACTS / "metrics.json"
        if metrics_path.exists():
            _metrics = json.loads(metrics_path.read_text())
    return _model


class PredictRequest(BaseModel):
    features: list[float] = Field(..., min_length=4, max_length=4)


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "model_loaded": (ARTIFACTS / "model.joblib").exists()}


@app.get("/model-info")
def model_info() -> dict:
    load_model()
    return {
        "model": type(_model).__name__,
        "features": FEATURE_NAMES,
        "classes": CLASS_NAMES,
        "training_metrics": _metrics,
    }


@app.post("/predict")
def predict(request: PredictRequest) -> dict:
    model = load_model()
    start = time.perf_counter()
    frame = pd.DataFrame([request.features], columns=FEATURE_NAMES)
    class_id = int(model.predict(frame)[0])
    probabilities = model.predict_proba(frame)[0].tolist()
    LATENCY.observe(time.perf_counter() - start)
    PREDICTIONS.labels(class_name=CLASS_NAMES[class_id]).inc()
    return {
        "class_id": class_id,
        "class_name": CLASS_NAMES[class_id],
        "probabilities": dict(zip(CLASS_NAMES, probabilities)),
    }
