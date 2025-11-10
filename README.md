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
