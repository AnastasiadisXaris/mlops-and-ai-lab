"""Prepare stage: split Iris into train/test CSVs."""

import os

import yaml
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split


def main():
    with open("params.yaml") as f:
        params = yaml.safe_load(f)["prepare"]
    iris = load_iris(as_frame=True)
    df = iris.frame
    train, test = train_test_split(
        df,
        test_size=params["test_size"],
        random_state=params["random_state"],
        stratify=df["target"],
    )
    os.makedirs("data", exist_ok=True)
    train.to_csv("data/train.csv", index=False)
    test.to_csv("data/test.csv", index=False)
    print(f"train={len(train)} test={len(test)}")


if __name__ == "__main__":
    main()
