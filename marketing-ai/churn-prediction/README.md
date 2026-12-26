# Marketing AI — Churn Prediction

A marketing analytics example that predicts which subscription customers are likely to churn, and turns model scores into risk segments a marketing team can act on. Retaining an existing customer is usually cheaper than acquiring a new one, so early churn signals let the team spend retention budget where it matters most.

## Synthetic data

`churn.py` generates 2,000 synthetic customers with a logistic churn probability driven by:

- `tenure_months` — how long the customer has subscribed (longer tenure, lower churn)
- `monthly_spend` — average monthly spend
- `support_tickets` — number of support tickets (more tickets, higher churn)
- `days_since_last_login` — recency of engagement (longer absence, higher churn)
- `discount_rate` — current discount (higher discount, lower churn)
- `contract_monthly` — 1 for month-to-month contracts, 0 for longer contracts

A `RandomForestClassifier` is trained on an 80/20 stratified split and evaluated with accuracy and ROC-AUC.

## Risk segments and marketing actions

Each scored customer gets a `churn_probability` and a `risk_segment`:

| Segment | Probability | Suggested marketing action |
| --- | --- | --- |
| high | >= 0.7 | Retention offer and personal outreach (account manager call, save offer) |
| medium | >= 0.4 | Engagement campaign (feature education, check-in email, webinar invite) |
| low | < 0.4 | Loyalty program and upsell/cross-sell offers |

## Run it

```bash
pip install -r requirements.txt
python churn.py
```

This prints the metrics (accuracy, ROC-AUC, churn rate) and the number of customers per risk segment.

## Test it

```bash
pytest test_churn.py -v
```

## Note on real data

The data here is synthetic and the relationships are built in by construction. With real customer data, validate the model on a time-based holdout, check calibration, and run a fairness review across customer groups before using scores to target offers, so retention actions do not systematically disadvantage a segment.
