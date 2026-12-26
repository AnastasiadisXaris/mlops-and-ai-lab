"""Check incoming data for drift against the training reference (PSI).

Usage:
    python drift_check.py                 # synthetic shifted batch (demo)
    python drift_check.py batch.csv       # your own CSV with the 4 features

Exit code 1 when any feature exceeds the PSI threshold, so it can gate
a pipeline or a scheduled job.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ARTIFACTS = Path(__file__).parent / "artifacts"
PSI_THRESHOLD = 0.2  # >0.2 = significant shift (common rule of thumb)


def psi(reference: np.ndarray, current: np.ndarray, bins: int = 10) -> float:
    breakpoints = np.quantile(reference, np.linspace(0, 1, bins + 1))
    breakpoints[0], breakpoints[-1] = -np.inf, np.inf
    ref_pct = np.histogram(reference, breakpoints)[0] / len(reference)
    cur_pct = np.histogram(current, breakpoints)[0] / len(current)
    ref_pct = np.clip(ref_pct, 1e-4, None)
    cur_pct = np.clip(cur_pct, 1e-4, None)
    return float(np.sum((cur_pct - ref_pct) * np.log(cur_pct / ref_pct)))


def main() -> int:
    reference = pd.read_csv(ARTIFACTS / "reference.csv")
    if len(sys.argv) > 1:
        current = pd.read_csv(sys.argv[1])
    else:  # demo: same distribution, shifted mean
        rng = np.random.default_rng(0)
        current = reference + rng.normal(0.5, 0.1, reference.shape)

    drifted = False
    for column in reference.columns:
        score = psi(reference[column].to_numpy(), current[column].to_numpy())
        status = "DRIFT" if score > PSI_THRESHOLD else "ok"
        drifted |= score > PSI_THRESHOLD
        print(f"{column:20s} PSI={score:.3f}  {status}")
    return 1 if drifted else 0


if __name__ == "__main__":
    raise SystemExit(main())
