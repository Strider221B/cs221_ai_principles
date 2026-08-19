from torch import nn

class LinearMLP(nn.Module):
    def __init__(self, input_dim: int, hidden_dim: int, num_classes: int):  # @inspect input_dim hidden_dim num_classes
        super().__init__()
        # Maps input to hidden layer pre-nonlinearity
        self.w1 = nn.Linear(input_dim, hidden_dim)
        # Maps hidden layer to output logits
        self.w2 = nn.Linear(hidden_dim, num_classes)
    
    def forward(self, x): 
        # Maps input to hidden layer (learned feature map)
        hidden = self.w1(x)  
        # Maps hidden layer to output logits
        logits = self.w2(hidden) 
        return logits

    def asdict(self):
        return list(self.named_parameters())
