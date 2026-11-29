#!/usr/bin/env python3
"""
visualization.py

Generate all figures for the CIST-2026 paper:
  1. Conceptual diagram (matplotlib-based schematic)
  2. Transition probability heatmap
  3. Benchmark bar chart
  4. Cloud-balance analogy time series
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from scipy.special import expit
from pathlib import Path

FIG_DIR = Path("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

def plot_transition_heatmap(
    b_c=0.87,
    c_c=0.60,
    kappa=12.0,
    save_path="figures/fig_heatmap.pdf",
):
    """
    Plot the (B,C) transition probability landscape.
    """
    b_grid = np.linspace(0, 1, 200)
    c_grid = np.linspace(0, 1, 200)
    B, C = np.meshgrid(b_grid, c_grid)
    P_T = expit(kappa * (B - b_c) * (C - c_c))

    fig, ax = plt.subplots(figsize=(6, 5))
    colors = ["#440154", "#31688e", "#35b779", "#fde725"]  # viridis-like
    cmap = LinearSegmentedColormap.from_list("cist", colors)
    im = ax.contourf(B, C, P_T, levels=50, cmap=cmap, vmin=0, vmax=1)
    cbar = fig.colorbar(im, ax=ax)
    cbar.set_label(r"$P_T(C,B)$", fontsize=11)

    # Benchmark points
    benchmarks = {
        "Moberly-Jourdain": (0.95, 0.90),
        "Deep jhana": (0.98, 0.75),
        "Lucid dream": (0.85, 0.65),
        "Bus-nap": (0.72, 0.55),
        "Random": (0.30, 0.20),
    }
    for label, (b, c) in benchmarks.items():
        ax.plot(b, c, "ro", markersize=6)
        ax.annotate(label, (b, c), textcoords="offset points", xytext=(5, 5),
                    fontsize=8, color="red")

    ax.axvline(b_c, color="white", linestyle="--", linewidth=1)
    ax.axhline(c_c, color="white", linestyle="--", linewidth=1)
    ax.set_xlabel(r"Balance $B$", fontsize=12)
    ax.set_ylabel(r"Coupling $C$", fontsize=12)
    ax.set_title("CIST transition probability landscape", fontsize=13)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.savefig(save_path.with_suffix(".png"), dpi=300)
    plt.close()
    print(f"[visualization] Saved heatmap to {save_path}")

def plot_benchmark_bar_chart(
    csv_path="data/cist_benchmark_cases.csv",
    save_path="figures/fig_benchmarks.pdf",
):
    """Bar chart of benchmark transition probabilities."""
    df = pd.read_csv(csv_path)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.barh(df["case"], df["P_T"], color="steelblue", edgecolor="navy")
    ax.set_xlim(0, 1.05)
    ax.set_xlabel(r"$P_T(C,B)$", fontsize=12)
    ax.set_title("Benchmark case transition probabilities", fontsize=13)

    for bar, p in zip(bars, df["P_T"]):
        width = bar.get_width()
        ax.text(width + 0.02, bar.get_y() + bar.get_height() / 2,
                f"{p:.3f}", va="center", fontsize=10)

    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.savefig(save_path.with_suffix(".png"), dpi=300)
    plt.close()
    print(f"[visualization] Saved benchmark chart to {save_path}")

def plot_cloud_balance_analogy(
    csv_path="data/cloud_balance_analogy.csv",
    save_path="figures/fig_clouds.pdf",
):
    """Plot the cloud-balance analogy time series."""
    df = pd.read_csv(csv_path)
    hours = np.array([-6, -5, -4, -3, -2, -1, 0])
    cols = [f"h_{h}" for h in hours]
    mean_cb = df[cols].mean(axis=0).values
    sem_cb = df[cols].std(axis=0).values / np.sqrt(len(df))

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.errorbar(hours, mean_cb, yerr=sem_cb, fmt="-o", color="darkblue",
                capsize=4, linewidth=2, markersize=6)
    ax.axhline(0.5, color="gray", linestyle="--", linewidth=0.8, alpha=0.7)
    ax.set_xlabel("Hours before precipitation", fontsize=12)
    ax.set_ylabel("Cloud-balance index $CB$", fontsize=12)
    ax.set_title("Atmospheric balance analogy (synthetic data)", fontsize=13)
    ax.grid(True, alpha=0.3)
    ax.set_xlim(-6.5, 0.5)

    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.savefig(save_path.with_suffix(".png"), dpi=300)
    plt.close()
    print(f"[visualization] Saved cloud-balance figure to {save_path}")

def plot_dataset_distribution(
    csv_path="data/cist_synthetic_meditation.csv",
    save_path="figures/fig_distribution.pdf",
):
    """Plot the distribution of B and C in the synthetic dataset."""
    df = pd.read_csv(csv_path)

    fig, axes = plt.subplots(1, 3, figsize=(12, 3.5))

    axes[0].hist(df["B"], bins=40, color="teal", edgecolor="white", alpha=0.8)
    axes[0].axvline(0.87, color="red", linestyle="--", label=r"$B_c=0.87$")
    axes[0].set_xlabel(r"Balance $B$")
    axes[0].set_ylabel("Count")
    axes[0].set_title("Distribution of balance $B$")
    axes[0].legend()

    axes[1].hist(df["C"], bins=40, color="coral", edgecolor="white", alpha=0.8)
    axes[1].axvline(0.60, color="red", linestyle="--", label=r"$C_c=0.60$")
    axes[1].set_xlabel(r"Coupling $C$")
    axes[1].set_ylabel("Count")
    axes[1].set_title("Distribution of coupling $C$")
    axes[1].legend()

    axes[2].scatter(df["B"], df["C"], c=df["P_T"], cmap="viridis",
                    s=15, alpha=0.6, edgecolors="none")
    axes[2].set_xlabel(r"Balance $B$")
    axes[2].set_ylabel(r"Coupling $C$")
    axes[2].set_title("Sessions colored by $P_T$")
    cbar = fig.colorbar(axes[2].collections[0], ax=axes[2])
    cbar.set_label(r"$P_T$")

    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.savefig(save_path.with_suffix(".png"), dpi=300)
    plt.close()
    print(f"[visualization] Saved distribution figure to {save_path}")

if __name__ == "__main__":
    plot_transition_heatmap()
    plot_benchmark_bar_chart()
    plot_cloud_balance_analogy()
    plot_dataset_distribution()
