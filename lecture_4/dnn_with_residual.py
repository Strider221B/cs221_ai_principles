import torch
from torch import nn

class DNNWithResidual(nn.Module):
    
    def __init__(self, input_dim: int, hidden_dim: int, num_classes: int):  # @inspect input_dim hidden_dim num_classes
        super().__init__()
        self.w1 = nn.Linear(input_dim, hidden_dim)
        self.w2 = nn.Linear(hidden_dim, hidden_dim)
        self.w3 = nn.Linear(hidden_dim, num_classes)
    
    def forward(self, x):
        x = self._relu(self.w1(x)) 
        x = x + self._relu(self.w2(x))
        x = self.w3(x)
        return x

    def asdict(self):
        return list(self.named_parameters())

    @staticmethod
    def _relu(x: torch.Tensor) -> torch.Tensor:
        return torch.maximum(x, torch.zeros_like(x))