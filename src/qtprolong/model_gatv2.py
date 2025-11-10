
import torch
import torch.nn as nn
from torch_geometric.nn import GATv2Conv, global_mean_pool

class GATv2Classifier(torch.nn.Module):
    def __init__(self, in_dim: int, hidden: int = 64, heads: int = 4, layers: int = 3, dropout: float = 0.1):
        super().__init__()
        self.convs = torch.nn.ModuleList()
        dim = in_dim
        for l in range(layers):
            self.convs.append(GATv2Conv(dim, hidden, heads=heads, dropout=dropout, edge_dim=1))
            dim = hidden * heads
        self.dropout = nn.Dropout(dropout)
        self.lin = nn.Linear(dim, 1)

    def forward(self, data):
        x, edge_index, edge_attr, batch = data.x, data.edge_index, data.edge_attr, data.batch
        for conv in self.convs:
            x = conv(x, edge_index, edge_attr)
            x = torch.relu(x)
        x = global_mean_pool(x, batch)
        x = self.dropout(x)
        logit = self.lin(x).squeeze(-1)
        return logit
