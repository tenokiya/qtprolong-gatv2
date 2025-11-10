# Model Card — QT Prolongation Risk (GATv2)

## 1. Intended Use
- **Task**: Binary risk scoring for QT prolongation (structure-based).
- **Audience**: Research use by computational pharmacology / toxicology teams.
- **Out-of-scope**: Clinical decision-making or individual patient care.

## 2. Data & Labels (high-level)
- In vitro hERG (PubChem AID 1671200) and pharmacovigilance FAERS-derived labels (sensitivity analyses: SMQ-Narrow / SMQ-Broad / VT/VF inclusion) [summary only; raw DB not redistributed].

## 3. Model
- Architecture: GATv2 (PyTorch Geometric).
- Input: Canonical SMILES → molecular graph featurization.
- Output: Probability `p_hat` (0–1). Default operating point: Youden-optimal on internal validation [note thresholds may shift by cohort].

## 4. Metrics (internal)
- ROC-AUC / PR-AUC on 5-fold CV [summaries; exact numbers see `results/metrics_table.csv` in paper SI].

## 5. Limitations / Risks
- Label noise (pharmacovigilance under/over-reporting).
- Chemical domain of applicability (DoA) bounded by training chemistry.
- **Not** a clinical diagnostic: use for research prioritization only.

## 6. Ethical & Safety Considerations
- Potential for misuse if treated as a definitive safety signal.
- Recommend orthogonal evidence: in vitro/ in vivo / clinical signals.

## 7. How to Reproduce Inference
See README “Quickstart (Colab/Conda)”.

## 8. License & Weights
- Code: MIT.
- Weights: distributed via Git LFS / Release; redistribution terms follow repository LICENSE unless otherwise noted.

## 9. Citation
See `CITATION.cff`.

