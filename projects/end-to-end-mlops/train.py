"""Train a model, track the run in MLflow, and save artifacts for serving.

Usage:
    python train.py

Outputs:
    artifacts/model.joblib     trained model
    artifacts/reference.csv    training features (reference for drift checks)
    artifacts/metrics.json     evaluation metrics
    MLflow run with params, metrics and the logged model.
"""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split

ARTIFACTS = Path(__file__).parent / "artifacts"
PARAMS = {"n_estimators": 200, "max_depth": None, "random_state": 42}


def main() -> None:
    iris = load_iris(as_frame=True)
    X, y = iris.data, iris.target
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(**PARAMS)
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    metrics = {
        "accuracy": float(accuracy_score(y_test, preds)),
        "f1_macro": float(f1_score(y_test, preds, average="macro")),
    }

    ARTIFACTS.mkdir(exist_ok=True)
    joblib.dump(model, ARTIFACTS / "model.joblib")
    X_train.to_csv(ARTIFACTS / "reference.csv", index=False)
    (ARTIFACTS / "metrics.json").write_text(json.dumps(metrics, indent=2))

    mlflow.set_experiment("end-to-end-mlops")
    with mlflow.start_run():
        mlflow.log_params(PARAMS)
        mlflow.log_metrics(metrics)
        mlflow.sklearn.log_model(model, artifact_path="model")

    print(f"Saved model and reference data to {ARTIFACTS}")
    print(f"Metrics: {metrics}")


if __name__ == "__main__":
    main()
