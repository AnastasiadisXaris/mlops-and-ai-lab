# Orchestration Example (Prefect)

A minimal [Prefect](https://www.prefect.io/) orchestration example for an ML training pipeline. The `mlops-training-pipeline` flow runs four tasks in sequence:

**load → train → evaluate → drift check**

1. **load_data** — loads the Iris dataset (with `retries=2` and a 5-second retry delay, so transient failures are retried automatically).
2. **train_model** — splits the data (stratified, `random_state=42`) and trains a `RandomForestClassifier`.
3. **evaluate** — reports accuracy on the held-out test set.
4. **drift_check** — a simple mean-shift drift check comparing each feature's mean between the training (reference) and test (current) data; features shifting by more than 20% are flagged.

## Run it

```bash
pip install -r requirements.txt
python pipeline.py
```

Expected output includes the accuracy, any drifted features, and a result dictionary such as `{'accuracy': 1.0, 'drifted_features': []}`.

## Test it

```bash
pytest test_pipeline.py -v
```

The test runs the full flow and asserts accuracy above 0.8 and that `drifted_features` is a list.

## Scheduling

To run the pipeline on a schedule, deploy it with Prefect and attach a cron schedule, for example:

```bash
prefect deploy pipeline.py:training_pipeline --name mlops-training --cron "0 6 * * *"
```

This registers a deployment that runs daily at 06:00; a Prefect worker (or Prefect Cloud) then executes the scheduled runs.

## Alternatives

Prefect's Python-first, decorator-based API keeps small pipelines lightweight. For larger teams that need a central scheduler UI, a large ecosystem of operators, and strict DAG definitions, [Apache Airflow](https://airflow.apache.org/) is the common alternative.
