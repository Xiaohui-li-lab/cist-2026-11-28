#!/usr/bin/env python3
"""
analysis.py

Statistical analysis of the synthetic CIST dataset:
  - distribution summary
  - critical threshold detection
  - transition-rate bimodality
  - cloud-balance analogy (synthetic meteorological data)
"""

import numpy as np
import pandas as pd
from scipy import stats
from pathlib import Path

def analyze_dataset(csv_path="data/cist_synthetic_meditation.csv"):
    """Analyze the synthetic CIST dataset."""
    df = pd.read_csv(csv_path)

    summary = {
        "n_sessions": len(df),
        "mean_B": df["B"].mean(),
        "std_B": df["B"].std(),
        "mean_C": df["C"].mean(),
        "std_C": df["C"].std(),
        "transition_rate": df["reported"].mean(),
        "threshold_B_0_85": (df["B"] > 0.85).mean(),
        "high_B_high_C_rate": (
            (df["B"] > 0.85) & (df["C"] > 0.60)
        ).mean(),
    }

    # Test: reported transitions cluster above B_c
    above_threshold = df[df["B"] > 0.87]["reported"].mean()
    below_threshold = df[df["B"] <= 0.87]["reported"].mean()
    summary["reported_rate_above_Bc"] = above_threshold
    summary["reported_rate_below_Bc"] = below_threshold

    print("[analysis] Dataset summary:")
    for k, v in summary.items():
        if isinstance(v, float):
            print(f"  {k}: {v:.4f}")
        else:
            print(f"  {k}: {v}")

    return summary

def cloud_balance_analogy(n_events=240, save_path="data/cloud_balance_analogy.csv"):
    """
    Synthetic demonstration of the cloud-balance analogy.

    NOTE: This is generated data for illustrative purposes only.
    Replace with real MODIS cloud-fraction data for actual publication.
    """
    rng = np.random.default_rng(2026)

    hours = np.arange(-6, 1)
    base_cb = 0.50
    trend = 0.28 * (hours + 6) / 6.0  # rises from 0 to 0.28 over 6 hours
    noise = rng.normal(0, 0.03, size=(n_events, len(hours)))
    cb_values = base_cb + trend + noise

    df = pd.DataFrame(cb_values, columns=[f"h_{h}" for h in hours])
    df["event_id"] = np.arange(n_events)

    # Compute mean change and t-test
    mean_cb = df[[f"h_{h}" for h in hours]].mean(axis=0).values
    delta = mean_cb[-1] - mean_cb[0]
    sem = df[[f"h_{h}" for h in hours]].std(axis=0).values / np.sqrt(n_events)
    t_stat, p_value = stats.ttest_1samp(
        df["h_0"].values - df["h_-6"].values, popmean=0
    )

    Path(save_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(save_path, index=False)

    print(f"[analysis] Cloud-balance analogy (n={n_events}):")
    print(f"  mean CB at h=-6: {mean_cb[0]:.3f}")
    print(f"  mean CB at h=0:  {mean_cb[-1]:.3f}")
    print(f"  delta: {delta:.3f}")
    print(f"  t({n_events-1}) = {t_stat:.3f}, p = {p_value:.2e}")

    return df, mean_cb, delta, t_stat, p_value

def write_summary(
    dataset_summary,
    cloud_results,
    out_path="results/summary.txt",
):
    """Write a human-readable summary file."""
    df_cloud, mean_cb, delta, t_stat, p_value = cloud_results
    n_events = len(df_cloud)

    lines = [
        "CIST-2026 Analysis Summary",
        "=" * 40,
        "",
        "Synthetic dataset (N={})".format(dataset_summary["n_sessions"]),
        "  Mean B: {:.4f}".format(dataset_summary["mean_B"]),
        "  Mean C: {:.4f}".format(dataset_summary["mean_C"]),
        "  Overall transition rate: {:.4f}".format(dataset_summary["transition_rate"]),
        "  Fraction with B > 0.85: {:.4f}".format(dataset_summary["threshold_B_0_85"]),
        "  Fraction with B>0.85 & C>0.60: {:.4f}".format(
            dataset_summary["high_B_high_C_rate"]
        ),
        "  Reported rate above B_c=0.87: {:.4f}".format(
            dataset_summary["reported_rate_above_Bc"]
        ),
        "  Reported rate below B_c=0.87: {:.4f}".format(
            dataset_summary["reported_rate_below_Bc"]
        ),
        "",
        "Cloud-balance analogy (n={})".format(n_events),
        "  CB at -6h: {:.3f}".format(mean_cb[0]),
        "  CB at  0h: {:.3f}".format(mean_cb[-1]),
        "  Delta: {:.3f}".format(delta),
        "  t({}) = {:.3f}, p = {:.2e}".format(n_events - 1, t_stat, p_value),
        "",
        "NOTE: Cloud-balance data are synthetic. Replace with MODIS for real analysis.",
    ]

    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"[analysis] Wrote summary to {out_path}")

if __name__ == "__main__":
    ds_summary = analyze_dataset()
    cloud_results = cloud_balance_analogy()
    write_summary(ds_summary, cloud_results)
