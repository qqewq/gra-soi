import torch
import torch.nn as nn

class TheoryMappingNet(nn.Module):
    """F: R^d -> R^d, preserves state space dimension."""
    def __init__(self, input_dim, hidden_dim=128, num_layers=3):
        super().__init__()
        layers = []
        in_dim = input_dim
        for _ in range(num_layers - 1):
            layers.extend([
                nn.Linear(in_dim, hidden_dim),
                nn.BatchNorm1d(hidden_dim),
                nn.ReLU(),
                nn.Dropout(0.1)
            ])
            in_dim = hidden_dim
        layers.append(nn.Linear(in_dim, input_dim))
        self.net = nn.Sequential(*layers)

    def forward(self, x):
        return self.net(x)
