"""Customer churn prediction example for marketing analytics.

Synthetic subscription data -> RandomForest -> churn risk segments
that a marketing team can act on (retention offers, win-back).
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.model_selection import train_test_split

FEATURES = [
    "tenure_months",
    "monthly_spend",
    "support_tickets",
    "days_since_last_login",
    "discount_rate",
    "contract_monthly",
]


def generate_customers(n=2000, random_state=42):
    rng = np.random.default_rng(random_state)
    tenure = rng.integers(1, 60, n)
    spend = rng.normal(60, 25, n).clip(5, 200)
    tickets = rng.poisson(1.5, n)
    last_login = rng.integers(0, 90, n)
    discount = rng.choice([0, 0.1, 0.2, 0.3], n)
    monthly_contract = rng.integers(0, 2, n)
    logit = (
        -0.05 * tenure
        + 0.35 * tickets
        + 0.03 * last_login
        - 2.0 * discount
        + 0.8 * monthly_contract
        - 0.01 * spend
    )
    probability = 1 / (1 + np.exp(-logit))
    churn = (rng.random(n) < probability).astype(int)
    return pd.DataFrame(
        {
            "tenure_months": tenure,
            "monthly_spend": spend.round(2),
            "support_tickets": tickets,
            "days_since_last_login": last_login,
            "discount_rate": discount,
            "contract_monthly": monthly_contract,
            "churn": churn,
        }
    )


def risk_segment(probability):
    if probability >= 0.7:
        return "high"
    if probability >= 0.4:
        return "medium"
    return "low"


def train_and_evaluate(df=None):
    df = generate_customers() if df is None else df
    X_train, X_test, y_train, y_test = train_test_split(
        df[FEATURES],
        df["churn"],
        test_size=0.2,
        random_state=42,
        stratify=df["churn"],
    )
    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)
    probabilities = model.predict_proba(X_test)[:, 1]
    metrics = {
        "accuracy": accuracy_score(y_test, probabilities >= 0.5),
        "roc_auc": roc_auc_score(y_test, probabilities),
        "churn_rate": float(df["churn"].mean()),
    }
    scored = X_test.copy()
    scored["churn_probability"] = probabilities.round(3)
    scored["risk_segment"] = [risk_segment(p) for p in probabilities]
    return model, metrics, scored


if __name__ == "__main__":
    _, metrics, scored = train_and_evaluate()
    print({k: round(v, 3) for k, v in metrics.items()})
    print(scored["risk_segment"].value_counts().to_dict())
