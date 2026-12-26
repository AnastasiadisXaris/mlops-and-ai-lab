"""Smoke tests: train -> serve -> drift, without MLflow server."""

import subprocess
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

PROJECT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT))


@pytest.fixture(scope="module", autouse=True)
def trained_model():
    subprocess.run([sys.executable, "train.py"], cwd=PROJECT, check=True)


def test_health_and_predict():
    from app import app

    client = TestClient(app)
    assert client.get("/health").json()["status"] == "ok"
    response = client.post("/predict", json={"features": [5.1, 3.5, 1.4, 0.2]})
    assert response.status_code == 200
    assert response.json()["class_name"] == "setosa"


def test_predict_validation():
    from app import app

    client = TestClient(app)
    assert client.post("/predict", json={"features": [1.0]}).status_code == 422


def test_drift_detects_shift():
    result = subprocess.run(
        [sys.executable, "drift_check.py"], cwd=PROJECT, capture_output=True
    )
    assert result.returncode == 1  # demo batch is shifted -> drift
    assert b"DRIFT" in result.stdout
