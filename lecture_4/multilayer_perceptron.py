import torch
from torch import nn

class MultiLayerPerceptron(nn.Module):

    @staticmethod
    def relu(x: torch.Tensor) -> torch.Tensor:
        # the balance: linear activation functions have great gradients but non-linear ones have better expressivity.
        return torch.maximum(x, torch.zeros_like(x))
    
    def __init__(self, input_dim: int, hidden_dim: int, num_classes: int):  # @inspect input_dim hidden_dim num_classes
        super().__init__()
        # Maps input to hidden layer pre-nonlinearity
        self.w1 = nn.Linear(input_dim, hidden_dim)
        # Maps hidden layer to output logits
        self.w2 = nn.Linear(hidden_dim, num_classes)
    
    def forward(self, x):  # @inspect x
        # Maps input to hidden layer (learned feature map)
        x_transformed = self.w1(x)  
        # similar to kernel trick in SVM, apply a non-linear transformation so that a linear model can behave 
        # as a non-linear model in the original dimmensional space because the orignal input has been moved to
        # a different dimentional space.
        hidden = self.relu(x_transformed) 
        # Maps hidden layer to output logits
        logits = self.w2(hidden)  # @inspect logits
        return logits

    def asdict(self):
        return list(self.named_parameters())
