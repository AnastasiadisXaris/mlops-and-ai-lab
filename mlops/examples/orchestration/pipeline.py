"""Prefect orchestration example: train -> evaluate -> drift check."""

from prefect import flow, task
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


@task(retries=2, retry_delay_seconds=5)
def load_data():
    iris = load_iris(as_frame=True)
    return iris.data, iris.target


@task
def train_model(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    return model, X_train, X_test, y_test


@task
def evaluate(model, X_test, y_test):
    accuracy = accuracy_score(y_test, model.predict(X_test))
    print(f"Accuracy: {accuracy:.2f}")
    return accuracy


@task
def drift_check(reference, current, threshold=0.2):
    """Simple mean-shift drift check per feature."""
    drifted = []
    for col in reference.columns:
        ref_mean = reference[col].mean()
        cur_mean = current[col].mean()
        shift = abs(cur_mean - ref_mean) / (abs(ref_mean) + 1e-9)
        if shift > threshold:
            drifted.append(col)
    print(f"Drifted features: {drifted or 'none'}")
    return drifted


@flow(name="mlops-training-pipeline")
def training_pipeline():
    X, y = load_data()
    model, X_train, X_test, y_test = train_model(X, y)
    accuracy = evaluate(model, X_test, y_test)
    drifted = drift_check(X_train, X_test)
    return {"accuracy": accuracy, "drifted_features": drifted}


if __name__ == "__main__":
    result = training_pipeline()
    print(result)
