# Model Card — QT Prolongation Risk Predictor (GATv2)

## Intended Use
- Early discovery prioritization, analog ranking, assay re-testing prioritization.
- **Not for clinical decision making.**

## Training Data (概要)
- Structure-based features from SMILES; labels from in vitro hERG (AID 1671200) + FAERS-derived PT sets (Narrow/Broad/Original) [※MedDRAは同梱せず再構築スクリプトで対応].

## Performance (要約)
- ROC-AUC/PR-AUC（交差検証）・外部検証の要約値を後日追記。

## Limitations / Risks
- Label noise (FAERS), domain shift on novel chemotypes, 2D表現（曝露未考慮）。

## How to Reproduce
1) `env/requirements.txt` をインストール
2) 重み `models/gatv2_best.pt` を配置（LFS/Release/Zenodo経由）
3) `python scripts/04_infer.py --smiles data/example_smiles.csv --weights models/gatv2_best.pt -o preds.csv`

## Data & Licensing
- MedDRA 語彙は**同梱しない**（ユーザ側で再構築）。重みの再配布条件は `models/LICENSE_WEIGHTS` を参照。
