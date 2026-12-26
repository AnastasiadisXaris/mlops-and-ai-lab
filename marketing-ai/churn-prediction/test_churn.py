from churn import generate_customers, risk_segment, train_and_evaluate


def test_generate_customers_shape():
    df = generate_customers(n=100)
    assert len(df) == 100
    assert set(df["churn"].unique()) <= {0, 1}


def test_risk_segment_thresholds():
    assert risk_segment(0.9) == "high"
    assert risk_segment(0.5) == "medium"
    assert risk_segment(0.1) == "low"


def test_model_beats_random():
    _, metrics, scored = train_and_evaluate()
    assert metrics["roc_auc"] > 0.7
    assert set(scored["risk_segment"].unique()) <= {"low", "medium", "high"}
