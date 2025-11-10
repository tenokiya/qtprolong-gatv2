# qtprolong-gatv2
GATv2-based predictor for QT prolongation risk (hERG + FAERS-derived signals)
# QT Prolongation Risk Predictor (GATv2)

> GNN (GATv2)–based predictor of drug‐induced QT prolongation risk using SMILES as input.  
> Includes scripts for label rebuilding (FAERS + MedDRA PT sets), training, evaluation, and inference.  
> **MedDRA vocabulary is _not redistributed_; users must supply their own licensed copy.**

<!-- Optional badges (uncomment when ready) -->
<!--
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.xxxxxx.svg)](https://doi.org/10.5281/zenodo.xxxxxx)
-->

## ✨ Highlights
- **End-to-end pipeline**: label rebuild (Narrow/Broad/Original PT sets) → train → evaluate → infer
- **Reproducibility**: fixed seeds, pinned dependencies, JSON logs
- **Model card**: context of use, performance, and limitations (see `docs/ModelCard.md`)
- **Safe distribution**: MedDRA is not included; scripts rebuild labels on the user side

---

## Table of Contents
- [Repository Structure](#repository-structure)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [Rebuilding Labels (FAERS + MedDRA)](#rebuilding-labels-faers--meddra)
- [Training](#training)
- [Evaluation](#evaluation)
- [Inference](#inference)
- [Reproducibility & Logging](#reproducibility--logging)
- [Model Weights](#model-weights)
- [Context of Use & Limitations](#context-of-use--limitations)
- [Cite This Work](#cite-this-work)
- [License](#license)
- [Contact](#contact)
- [日本語の補足](#日本語の補足)

---

## Repository Structure
qtprolong-gatv2/
├─ src/qtprolong/ # core package (model, data, utils)
├─ scripts/
│ ├─ 01_build_labels.py # rebuild FAERS/MeddRA-derived labels (PT sets)
│ ├─ 02_train.py # training loop (saves best weights)
│ ├─ 03_eval.py # metrics, curves, reports
│ └─ 04_infer.py # SMILES → p_hat → class (CSV)
├─ data/
│ └─ example_smiles.csv # tiny example (10–50 rows) for smoke test
├─ models/
│ ├─ LICENSE_WEIGHTS # terms for pretrained weights
│ └─ (gatv2_best.pt) # optional via LFS/Release/Zenodo
├─ env/
│ ├─ requirements.txt
│ ├─ environment.yml
│ └─ Dockerfile
├─ tests/ # minimal smoke tests
├─ docs/
│ ├─ ModelCard.md
│ └─ CONTRIBUTING.md
├─ README.md
├─ LICENSE
└─ CITATION.cff


---

## Quick Start
### Option A) Conda (recommended)
```bash
conda env create -f env/environment.yml
conda activate qtprolong
python scripts/04_infer.py --smiles data/example_smiles.csv --weights models/gatv2_best.pt -o preds.csv
Option B) pip
bash
コードをコピーする
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r env/requirements.txt
python scripts/04_infer.py --smiles data/example_smiles.csv --weights models/gatv2_best.pt -o preds.csv
Option C) Docker
bash
コードをコピーする
docker build -t qtprolong:1.0 -f env/Dockerfile .
docker run --rm -v $PWD:/work -w /work qtprolong:1.0 \
  python scripts/04_infer.py --smiles data/example_smiles.csv --weights models/gatv2_best.pt -o preds.csv
Installation
Python: 3.10–3.11

Dependencies (key): torch, torch-geometric, rdkit, pandas, numpy, scikit-learn

Versions are pinned in env/requirements.txt / env/environment.yml.

Rebuilding Labels (FAERS + MedDRA)
⚠️ MedDRA terms are not redistributed. You must supply your own licensed MedDRA install path.

We provide three PT sets for sensitivity analyses:

narrow : TdP/QT-specific PTs (e.g., QT prolonged, TdP)

broad : MedDRA SMQ broad definition for QT/TdP

original : project’s original set (includes downstream VT/VF when specified)

bash
コードをコピーする
python scripts/01_build_labels.py \
  --meddra /path/to/meddra_root \
  --faers  /path/to/faers_root \
  --ptset narrow \            # narrow|broad|original
  --outdir outputs/labels

# Outputs include: rebuilt label CSVs, audit logs (CSV/JSON), and version stamps.
Training
bash
コードをコピーする
python scripts/02_train.py \
  --arch gatv2 \
  --split cv5 \
  --seed 42 \
  --outdir outputs/train_gatv2_cv5
# Saves best epoch weights (e.g., models/gatv2_best.pt) and metrics.json
Evaluation
bash
コードをコピーする
python scripts/03_eval.py \
  --pred  outputs/train_gatv2_cv5/preds_cv.csv \
  --outdir outputs/eval_gatv2_cv5
# Produces ROC/PR curves, AUCs, threshold sweep, confusion matrices, JSON reports
Inference
Input CSV must contain SMILES; optional CID, name.

bash
コードをコピーする
python scripts/04_infer.py \
  --smiles input.csv \
  --weights models/gatv2_best.pt \
  --threshold best_f1 \
  -o preds.csv
Output columns: CID (opt), name (opt), SMILES, p_hat, label_at_threshold
Invalid SMILES are written to invalid_smiles.csv.

Reproducibility & Logging
Global seeds (torch, numpy, random) are fixed.

CuDNN deterministic mode enabled where applicable.

Each run writes metrics.json and a line-wise train_log.jsonl (with library versions and seeds).

Model Weights
Pretrained weights can be distributed via Git LFS, GitHub Release, or Zenodo (DOI).

See models/LICENSE_WEIGHTS for redistribution terms.

If weights are external, place the download link/DOI here.

Context of Use & Limitations
Intended use: early discovery prioritization, analog ranking, and assay re-testing prioritization.
Not intended for clinical decision making or as a sole basis for regulatory submissions.

Limitations:

2D molecular representation (no 3D/PK exposure anchoring)

Label noise and reporting bias in FAERS

Potential domain shift on novel chemical spaces

See docs/ModelCard.md for details.

Cite This Work
If you use this repository, please cite the versioned release (add DOI after Zenodo integration):

java
コードをコピーする
@software{qtprolong_gatv2,
  title   = {QT Prolongation Risk Predictor (GATv2)},
  author  = {Enokiya, Tomoyuki and collaborators},
  year    = {2025},
  version = {1.0.0},
  doi     = {10.5281/zenodo.xxxxxx}
}
Also see CITATION.cff.

License
Code: MIT (see LICENSE)

Weights: see models/LICENSE_WEIGHTS

MedDRA: not redistributed; users must use their own licensed copy

Contact
Maintainer: tenokiya
Issues and feature requests: please open a GitHub Issue.
