
from typing import List, Optional
from rdkit import Chem
from rdkit.Chem.rdchem import BondType
import torch
from torch_geometric.data import Data

# 最小限の原子特徴（必要に応じて拡張可）
_ATOMS = [1, 6, 7, 8, 9, 15, 16, 17, 35, 53]  # H,C,N,O,F,P,S,Cl,Br,I

def atom_features(atom):
    Z = atom.GetAtomicNum()
    onehot = [1.0 if Z == z else 0.0 for z in _ATOMS]
    feats = onehot + [
        float(atom.GetDegree()),
        float(atom.GetFormalCharge()),
        float(atom.GetIsAromatic()),
        float(atom.IsInRing()),
    ]
    return feats

def bond_to_type(bond):
    bt = bond.GetBondType()
    if bt == BondType.SINGLE: return 0
    if bt == BondType.DOUBLE: return 1
    if bt == BondType.TRIPLE: return 2
    if bt == BondType.AROMATIC: return 3
    return 4

def mol_to_data(mol: Chem.Mol) -> Optional[Data]:
    if mol is None: return None
    mol = Chem.AddHs(mol)  # 学習時と揃える前提。不要なら外してください。
    n = mol.GetNumAtoms()
    if n == 0: return None

    x = torch.tensor([atom_features(mol.GetAtomWithIdx(i)) for i in range(n)], dtype=torch.float)
    edge_index = []
    edge_attr  = []
    for b in mol.GetBonds():
        i, j = b.GetBeginAtomIdx(), b.GetEndAtomIdx()
        t = bond_to_type(b)
        edge_index.extend([[i, j], [j, i]])
        edge_attr.extend([[t], [t]])
    if not edge_index:  # 単原子など
        edge_index = torch.empty((2,0), dtype=torch.long)
        edge_attr  = torch.empty((0,1), dtype=torch.float)
    else:
        edge_index = torch.tensor(edge_index, dtype=torch.long).t().contiguous()
        edge_attr  = torch.tensor(edge_attr, dtype=torch.float)

    return Data(x=x, edge_index=edge_index, edge_attr=edge_attr)
