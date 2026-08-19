from lecture_2.node import Node

class InputNode(Node):
    """Represents an input (leaf node) in the computation graph."""
    def __init__(self, name: str, value: float):
        super().__init__(name)
        self.value = value

    def forward(self):
        # Value is already set
        pass
    
    def backward(self):
        # No dependencies
        pass
