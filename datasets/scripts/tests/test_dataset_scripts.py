"""Tests for the dataset cleaning and splitting scripts."""

import importlib.util
from pathlib import Path

import pandas as pd
import pytest

SCRIPTS = Path(__file__).parent.parent


def load_module(name: str, relative_path: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / relative_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


cleaning = load_module("clean_consumer_conjoint", "cleaning/clean_consumer_conjoint.py")
splitting = load_module("split_train_val_test", "splitting/split_train_val_test.py")


@pytest.fixture
def sample_df() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "price": [10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
            "quality": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
            "brand": ["A", "B"] * 5,
            "choice": [0, 1] * 5,
        }
    )


def test_clean_dataset(sample_df):
    cleaned = cleaning.clean_dataset(sample_df)
    assert len(cleaned) == len(sample_df)
    assert "choice" in cleaned.columns
    assert cleaned.isna().sum().sum() == 0


def test_clean_dataset_drops_columns(sample_df):
    cleaned = cleaning.clean_dataset(sample_df, drop_cols=["quality"])
    assert "quality" not in cleaned.columns


def test_split_dataset_sizes(sample_df):
    train, val, test = splitting.split_dataset(sample_df)
    assert len(train) + len(val) + len(test) == len(sample_df)
    assert len(test) == 2
    assert len(val) == 1


def test_split_dataset_invalid_sizes(sample_df):
    with pytest.raises(ValueError):
        splitting.split_dataset(sample_df, test_size=0.6, val_size=0.5)
