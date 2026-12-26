from pipeline import training_pipeline


def test_training_pipeline_runs():
    result = training_pipeline()
    assert result["accuracy"] > 0.8
    assert isinstance(result["drifted_features"], list)
