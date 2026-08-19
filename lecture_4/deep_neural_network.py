from torch import nn
from lecture_4.multilayer_perceptron import MultiLayerPerceptron

class DeepNeuralNetwork(nn.Module):
    def __init__(self, input_dim: int, hidden_dim: int, num_classes: int):  # @inspect input_dim hidden_dim num_classes
        super().__init__()
        self._layer_1 = MultiLayerPerceptron(input_dim=input_dim, hidden_dim=hidden_dim, num_classes=hidden_dim)
        self._layer_2 = MultiLayerPerceptron(input_dim=hidden_dim, hidden_dim=hidden_dim, num_classes=num_classes)
    
    def forward(self, x):
        x = self._layer_1(x)
        x = self._layer_2(x)
        return x

    def asdict(self):
        return list(self.named_parameters())