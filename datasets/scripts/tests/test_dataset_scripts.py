"""Tests for the dataset cleaning and splitting scripts."""

import importlib.util
from pathlib import Path

import pandas as pd

SCRIPTS = Path(__file__).parent.parent


def load_module(name: str, relative_path: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / relative_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


cleaning = load_module("clean_consumer_conjoint", "cleaning/clean_consumer_conjoint.py")
splitting = load_module("split_train_val_test", "splitting/split_train_val_test.py")


def sample_df(rows: int = 20) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "respondent_id": range(rows),
            "task_id": [1] * rows,
            "price_level": [3] * rows,
            "quality": [4] * rows,
            "delivery_days": [3] * rows,
            "brand": ["A", "B"] * (rows // 2),
            "utility_score": [0.5] * rows,
            "purchase_intent": [0, 1] * (rows // 2),
        }
    )


def test_clean_keeps_valid_rows():
    cleaned = cleaning.clean(sample_df())
    assert len(cleaned) == 20
    assert "brand_encoded" in cleaned.columns


def test_clean_drops_duplicates_and_out_of_range():
    df = sample_df()
    df.loc[1] = df.loc[0]  # duplicate respondent/task
    df.loc[2, "price_level"] = 99  # out of range
    cleaned = cleaning.clean(df)
    assert len(cleaned) == 18


def test_stratified_split_sizes():
    train, val, test = splitting.stratified_split(
        sample_df(), target="purchase_intent", train_ratio=0.7, val_ratio=0.15, seed=42
    )
    assert len(train) + len(val) + len(test) == 20
    assert len(train) == 14
