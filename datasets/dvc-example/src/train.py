"""Train stage: fit RandomForest, save model + metrics."""

import json
import os
import pickle

import pandas as pd
import yaml
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


def main():
    with open("params.yaml") as f:
        params = yaml.safe_load(f)["train"]
    train = pd.read_csv("data/train.csv")
    test = pd.read_csv("data/test.csv")
    features = [c for c in train.columns if c != "target"]
    model = RandomForestClassifier(
        n_estimators=params["n_estimators"],
        random_state=params["random_state"],
    )
    model.fit(train[features], train["target"])
    accuracy = accuracy_score(test["target"], model.predict(test[features]))
    os.makedirs("models", exist_ok=True)
    with open("models/model.pkl", "wb") as f:
        pickle.dump(model, f)
    with open("metrics.json", "w") as f:
        json.dump({"accuracy": accuracy}, f, indent=2)
    print(f"accuracy={accuracy:.2f}")


if __name__ == "__main__":
    main()
