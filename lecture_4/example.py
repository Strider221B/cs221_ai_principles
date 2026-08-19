from dataclasses import dataclass

import torch

@dataclass(frozen=True)
class Example:
    x: torch.Tensor
    target_y: torch.Tensor
