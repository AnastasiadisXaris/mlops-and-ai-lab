# Data Versioning Example (DVC)

A minimal [DVC](https://dvc.org/) example that versions data, parameters, and metrics alongside code. The pipeline defined in `dvc.yaml` has two stages:

**prepare → train**

1. **prepare** (`src/prepare.py`) — splits the Iris dataset into `data/train.csv` and `data/test.csv`, using the `prepare` section of `params.yaml` (`test_size`, `random_state`).
2. **train** (`src/train.py`) — fits a `RandomForestClassifier` using the `train` section of `params.yaml` (`n_estimators`, `random_state`), saves the model to `models/model.pkl`, and writes accuracy to `metrics.json`.

DVC tracks the dependencies, parameters, and outputs of each stage in `dvc.lock`, so it knows exactly what to re-run when code, data, or parameters change. Metrics are stored uncached (`cache: false`) so `metrics.json` stays readable in git.

## Run it

```bash
pip install -r requirements.txt
```

Initialize DVC once at the repository root, if it is not initialized yet:

```bash
dvc init
```

Then reproduce the pipeline:

```bash
cd datasets/dvc-example
dvc repro
dvc metrics show
```

`dvc repro` runs only the stages whose dependencies or parameters changed; `dvc metrics show` prints the current accuracy from `metrics.json`.

## Change a parameter

Edit `params.yaml` (for example, set `train.n_estimators` to `200`) and run `dvc repro` again — DVC re-runs the affected stage and updates `dvc.lock` and `metrics.json`. Compare results across commits with `dvc metrics diff`.

## Remote storage

Data and model files are not committed to git (see `.gitignore`); instead, DVC stores them in a remote. Configure one, for example S3 or a local folder:

```bash
dvc remote add -d storage s3://my-bucket/dvc-store
# or a local folder:
dvc remote add -d storage /path/to/dvc-store
dvc push
dvc pull
```

`dvc push` uploads the versioned data/model files to the remote, and `dvc pull` downloads them on another machine after cloning the git repository.
