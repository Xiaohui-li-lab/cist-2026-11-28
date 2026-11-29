#!/usr/bin/env python3
"""
data_generation.py

Generate the synthetic CIST-2026 dataset of N=1000 simulated meditation or
altered-state sessions. Each session includes thought-rate, EEG theta/alpha
ratio, HRV coherence, derived balance B, coupling C, transition probability P_T,
and a binary reported transition indicator R.

The model operationalizes two core CIST conditions:
  B (balance)     = minimized cognitive entropy
  C (coupling)    = quantum-scale subtlety enabling coupling to universal field
  P_T(C,B)        = logistic transition probability
"""

import numpy as np
import pandas as pd
from scipy.special import expit
from pathlib import Path

def generate_cist_dataset(
    n_sessions: int = 1000,
    random_seed: int = 42,
    b_weights: tuple = (0.35, 0.40, 0.25),
    b_c: float = 0.87,
    c_c: float = 0.60,
    kappa: float = 12.0,
    save_path: str = "data/cist_synthetic_meditation.csv",
) -> pd.DataFrame:
    """
    Generate the synthetic CIST dataset.

    Parameters
    ----------
    n_sessions : int
        Number of simulated sessions.
    random_seed : int
        Random seed for reproducibility.
    b_weights : tuple
        Weights for (thought suppression, theta/alpha, HRV coherence) in B.
    b_c : float
        Critical balance threshold in the transition function.
    c_c : float
        Critical coupling threshold in the transition function.
    kappa : float
        Steepness parameter of the transition function.
    save_path : str
        Where to save the CSV file.

    Returns
    -------
    pd.DataFrame
        The generated dataset.
    """
    rng = np.random.default_rng(random_seed)

    # Raw physiological proxies
    thought_rate = rng.exponential(scale=12.0, size=n_sessions)  # thoughts/min
    theta_alpha = rng.beta(a=2.0, b=5.0, size=n_sessions)
    hrv_coherence = rng.beta(a=3.0, b=2.0, size=n_sessions)

    # Balance B: heuristic composite, then min-max normalized to [0, 1]
    b_raw = (
        b_weights[0] * (1.0 - np.tanh(thought_rate / 20.0))
        + b_weights[1] * theta_alpha
        + b_weights[2] * hrv_coherence
    )
    b_min, b_max = b_raw.min(), b_raw.max()
    b = (b_raw - b_min) / (b_max - b_min + 1e-12)

    # Coupling C: driven partly by theta_alpha as a coherence proxy
    c = 0.5 + 0.5 * theta_alpha + 0.1 * rng.standard_normal(n_sessions)
    c = np.clip(c, 0.0, 1.0)

    # Transition probability: logistic synergistic function
    p_t = expit(kappa * (b - b_c) * (c - c_c))

    # Binary reported transition
    reported = rng.binomial(n=1, p=p_t)

    df = pd.DataFrame({
        "session_id": np.arange(n_sessions),
        "thought_rate": thought_rate,
        "theta_alpha": theta_alpha,
        "hrv_coherence": hrv_coherence,
        "B": b,
        "C": c,
        "P_T": p_t,
        "reported": reported,
    })

    # Save
    Path(save_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(save_path, index=False)
    print(f"[data_generation] Saved {n_sessions} sessions to {save_path}")

    return df

if __name__ == "__main__":
    generate_cist_dataset()
