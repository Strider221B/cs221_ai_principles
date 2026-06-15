from graphviz import Digraph

class Node:
    """
    A node in the computation graph, which represents some computation of its dependencies.
    Each node has the following:
    - name (just for displaying)
    - dependencies (the nodes that this node depends on)
    - value (computed during the forward pass)
    - grad (computed during the backward pass)
    """
    def __init__(self, name: str, *dependencies):
        self.name = name
        self.dependencies = dependencies
        self.value = None
        self.grad = None
        self.forward()

    def forward(self):
        raise NotImplementedError

    def backward(self):
        raise NotImplementedError

    def asdict(self) -> dict:
        result = {
            "name": self.name,
            "value": self.value,
            "grad": self.grad,
        }
        if self.dependencies:
            result["dependencies"] = [dep.asdict() for dep in self.dependencies]
        return result

    def get_graphviz(self) -> Digraph:
        """
        Return a graph image of the computation graph.
        """
        dot = Digraph()
        visited = set()
        def recurse(node: Node):
            if id(node) in visited:
                return
            visited.add(id(node))
            for dep in node.dependencies:
                recurse(dep)
                dot.edge(str(id(dep)), str(id(node)))
            dot.node(str(id(node)), node.name)
        recurse(self)
        return dot
