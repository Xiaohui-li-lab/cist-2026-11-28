# CIST-2026: Consciousness-Induced Spacetime Transition

This repository contains the synthetic datasets, analysis code, and figure-generation scripts accompanying the paper:

> **Consciousness and Spacetime Transition II: A Field-Theoretic Hypothesis of Consciousness-Induced Temporal Navigation**  
> Xiaohui Li, Independent Researcher, Baoji, China  
> Correspondence: danceluck@163.com  
> ORCID: 0009-0003-8233-7191

## Repository Structure

- `src/data_generation.py` — Generate the synthetic meditation/altered-state dataset (N=1000).
- `src/analysis.py` — Statistical tests, threshold analysis, and summary reports.
- `src/visualization.py` — Generate all figures used in the paper.
- `src/benchmarks.py` — Benchmark cases from historical and daily-life reports.
- `notebooks/cist_demo.ipynb` — Interactive Jupyter notebook demonstrating the full pipeline.
- `latex/cist_figures.tex` — Self-contained LaTeX/TikZ/PGFPlots source for all figures.
- `data/` — Output directory for generated CSV files.
- `figures/` — Output directory for PNG/PDF figures.

## Quick Start

```bash
# 1. Clone and enter the repository
git clone https://github.com/xiaohui-li-lab/cist-2026.git
cd cist-2026

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the full pipeline
python src/data_generation.py
python src/benchmarks.py
python src/analysis.py
python src/visualization.py

# 4. View results
cat results/summary.txt
ls figures/





cist-2026-11-28/
├── README.md
├── requirements.txt
├── data/
│   └── .gitkeep
├── figures/
│   └── .gitkeep
├── src/
│   ├── __init__.py
│   ├── data_generation.py
│   ├── analysis.py
│   ├── visualization.py
│   └── benchmarks.py
├── notebooks/
│   └── cist_demo.ipynb
├── latex/
│   └── cist_figures.tex
└── results/
    └── summary.txt




Important Notes
The synthetic dataset is generated from the CIST model assumptions described in the paper. It demonstrates internal consistency, not external empirical validation.
The cloud-balance analysis is an analogy using synthetic meteorological data. For a real publication, replace it with actual MODIS data from NASA LAADS DAAC.
All benchmarks are scored by the author as a proof of concept. Future studies should use blinded independent raters.
Citation
If you use this code or dataset, please cite:

Bibtex
@misc{li2026cist,
  title={Consciousness and Spacetime Transition II: A Field-Theoretic Hypothesis of Consciousness-Induced Temporal Navigation},
  author={Li, Xiaohui},
  year={2026},
  howpublished={\url{https://github.com/xiaohui-li-lab/cist-2026}}
}
License
MIT License — see LICENSE file for details.

Yaml

---

## 2. `requirements.txt`

```text
numpy>=1.24.0
pandas>=2.0.0
scipy>=1.11.0
matplotlib>=3.7.0
seaborn>=0.12.0
jupyter>=1.0.0

