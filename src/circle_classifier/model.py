import torch
from torch import nn


class CircleClassifier(nn.Module):
    def __init__(self, hidden: int) -> None:
        super().__init__()

        self.network = nn.Sequential(
            nn.Linear(2, hidden),
            nn.ReLU(),
            nn.Linear(hidden, 1),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.network(x).squeeze(-1)
