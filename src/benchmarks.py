#!/usr/bin/env python3
"""
benchmarks.py

Assign B and C scores to five benchmark cases and compute their CIST transition
probabilities using Eq. (2) from the paper.
"""

import numpy as np
import pandas as pd
from scipy.special import expit
from pathlib import Path

def compute_transition_probability(b, c, b_c=0.87, c_c=0.60, kappa=12.0):
    """Compute P_T(C,B) from the CIST model."""
    return float(expit(kappa * (b - b_c) * (c - c_c)))

def evaluate_benchmarks(save_path="data/cist_benchmark_cases.csv"):
    """
    Evaluate historical/daily-life benchmark cases.

    Scores are consensus ratings by the author as a proof of concept.
    Future work should use independent blinded raters.
    """
    cases = [
        ("Moberly-Jourdain incident", 0.95, 0.90),
        ("Deep jhana meditation", 0.98, 0.75),
        ("Lucid dream onset", 0.85, 0.65),
        ("Bus-nap deja vu", 0.72, 0.55),
        ("Random waking moment", 0.30, 0.20),
    ]

    records = []
    for name, b, c in cases:
        p_t = compute_transition_probability(b, c)
        records.append({
            "case": name,
            "B": b,
            "C": c,
            "P_T": p_t,
        })

    df = pd.DataFrame(records)
    Path(save_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(save_path, index=False)
    print(f"[benchmarks] Saved benchmark evaluations to {save_path}")
    print(df.to_string(index=False))
    return df

if __name__ == "__main__":
    evaluate_benchmarks()
