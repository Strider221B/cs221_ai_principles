from lecture_2.node import Node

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

def topological_sort(node: Node) -> list[Node]:
    """
    Return node, the dependencies of node, their dependencies, etc. in topological order.
    where a node follows its dependencies.
    """
    visited: set[int] = set()
    result: list[Node] = []

    def traverse(node: Node):
        if id(node) in visited:
            return
        visited.add(id(node))
        for dep in node.dependencies:
            traverse(dep)
        result.append(node)

    traverse(node)
    return result

def backpropagation(root: Node):
    # Gather all the recursive dependencies of root in order for traversal.
    nodes = topological_sort(root)  # @stepover
    order = [node.name for node in nodes]  # @inspect order @stepover

    # Forward pass
    for node in nodes:  # @inspect node.name
        node.forward()  # @inspect root

    # Initialize all gradients to 0
    for node in nodes:  # @inspect node.name
        node.grad = np.zeros_like(node.value)  # @inspect root @stepover
    # ...except root
    root.grad = np.ones_like(root.value)  # @inspect root

    # Backward pass
    for node in reversed(nodes):  # @inspect node.name
        node.backward()  # @inspect root