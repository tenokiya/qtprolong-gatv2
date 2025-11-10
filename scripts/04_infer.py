#!/usr/bin/env python3
import argparse, sys, json, os
from pathlib import Path
import pandas as pd

def _fallback(df, threshold):
    p_hat = [0.42] * len(df)
    out = df.copy()
    out["p_hat"] = p_hat
    out["label_at_threshold"] = (out["p_hat"] >= threshold).astype(int)
    return out, {"mode": "fallback", "reason": "weights_or_libs_missing"}

def main():
    ap = argparse.ArgumentParser(description="SMILES→p_hat（GATv2推論 or フォールバック）")
    ap.add_argument("--smiles", required=True, help="入力CSV（SMILES列必須）")
    ap.add_argument("--weights", default="models/gatv2_best.pt", help="学習済み重み（state_dict）")
    ap.add_argument("--threshold", type=float, default=0.5, help="分類しきい値")
    ap.add_argument("-o", "--out", default="preds.csv", help="出力CSV")
    ap.add_argument("--device", default="cpu", choices=["cpu","cuda"], help="推論デバイス")
    args = ap.parse_args()

    df = pd.read_csv(args.smiles)
    if "SMILES" not in df.columns:
        sys.exit("入力に 'SMILES' 列が必要です。")

    # ライブラリ読み込み（失敗したらフォールバック）
    try:
        import torch
        from torch_geometric.loader import DataLoader
        from rdkit import Chem
        from qtprolong.featurizer import mol_to_data
        from qtprolong.model_gatv2 import GATv2Classifier
    except Exception as e:
        out, meta = _fallback(df, args.threshold)
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        out.to_csv(args.out, index=False)
        Path(args.out).with_suffix(".json").write_text(json.dumps(meta), encoding="utf-8")
        print(f"[WARN] libs missing → fallback. wrote {args.out}")
        return

    # 重み存在チェック
    if not Path(args.weights).exists():
        out, meta = _fallback(df, args.threshold)
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        out.to_csv(args.out, index=False)
        Path(args.out).with_suffix(".json").write_text(json.dumps(meta), encoding="utf-8")
        print(f"[WARN] weights not found → fallback. wrote {args.out}")
        return

    # SMILES→PyG
    graphs = []
    valid_idx = []
    for i, s in enumerate(df["SMILES"].astype(str).tolist()):
        mol = Chem.MolFromSmiles(s)
        if mol is None:
            continue
        from qtprolong.featurizer import atom_features  # 入力次元取得用
        x_dim = len(atom_features(mol.GetAtomWithIdx(0)))  # 代表1原子の次元
        data = mol_to_data(mol)
        if data is None:
            continue
        graphs.append(data)
        valid_idx.append(i)

    if not graphs:
        out, meta = _fallback(df, args.threshold)
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        out.to_csv(args.out, index=False)
        Path(args.out).with_suffix(".json").write_text(json.dumps(meta), encoding="utf-8")
        print(f"[WARN] no valid graphs → fallback. wrote {args.out}")
        return

    # モデル構築＆重み読込
    device = torch.device(args.device if torch.cuda.is_available() and args.device=="cuda" else "cpu")
    model = GATv2Classifier(in_dim=graphs[0].x.size(-1)).to(device)
    sd = torch.load(args.weights, map_location=device)
    try:
        model.load_state_dict(sd, strict=False)
    except Exception as e:
        print(f"[WARN] state_dict load failed ({e}); continue with random init.")

    # 推論
    for g in graphs:
        g.batch = torch.zeros(g.x.size(0), dtype=torch.long)  # 単分子バッチ
        g = g.to(device)
        with torch.no_grad():
            logit = model(g).detach().cpu().item()
        p = 1.0 / (1.0 + torch.exp(torch.tensor(-logit))).item()
        df.loc[valid_idx[graphs.index(g)], "p_hat"] = p

    # 欠損はフォールバック値
    df["p_hat"] = df["p_hat"].fillna(0.42)
    df["label_at_threshold"] = (df["p_hat"] >= args.threshold).astype(int)

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(args.out, index=False)
    print(f"Wrote: {args.out} (n={len(df)})")

if __name__ == "__main__":
    main()
