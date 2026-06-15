from node import Node

class Add(Node):
    """Add the dependencies."""
    def forward(self):  # @inspect self
        x, y = self.dependencies  # @inspect x.value y.value
        self.value = x.value + y.value  # @inspect self
    
    def backward(self):  # @inspect self
        x, y = self.dependencies
        x.grad += self.grad  # @inspect self
        y.grad += self.grad  # @inspect self    

class Subtract(Node):
    """Add the dependencies."""
    def forward(self):  # @inspect self
        x, y = self.dependencies  # @inspect x.value y.value
        self.value = x.value - y.value  # @inspect self
    
    def backward(self):  # @inspect self
        x, y = self.dependencies
        x.grad += self.grad  # @inspect self
        y.grad -= self.grad  # @inspect self


class Multiply(Node):
    """Multiply the two dependencies."""
    def forward(self):
        x, y = self.dependencies  # @inspect x.value y.value
        self.value = x.value @ y.value  # @inspect self.value
    
    def backward(self):  # @inspect self
        x, y = self.dependencies
        x.grad += self.grad @ y.value.T  # @inspect self
        y.grad += x.value.T @ self.grad  # @inspect self


class DotProduct(Node):
    """Multiply the two dependencies."""
    def forward(self):
        x, y = self.dependencies  # @inspect x.value y.value
        self.value = x.value @ y.value  # @inspect self.value
    
    def backward(self):  # @inspect self
        x, y = self.dependencies
        x.grad += self.grad * y.value  # @inspect self
        y.grad += x.value * self.grad  # @inspect self

class Squared(Node):
    """Raise the first dependency to the power of the second dependency."""
    def forward(self):
        x, = self.dependencies  # @inspect x.value
        self.value = x.value ** 2  # @inspect self.value
    
    def backward(self):  # @inspect self
        x, = self.dependencies
        x.grad += 2 * x.value * self.grad  # @inspect self
