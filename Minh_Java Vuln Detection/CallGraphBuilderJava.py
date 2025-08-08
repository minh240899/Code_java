"""
# Java Code Vulnerability Detection Pipeline

## 1. VulnerabilityDictionaryJava

**Purpose:** Maintain mappings between Java vulnerabilities (e.g., SQL injection, XSS, resource leaks) and relevant code keywords or API calls.

---

## 2. JavaASTParser

**Purpose:** Generate Abstract Syntax Trees (AST) from Java source files using JavaParser while preserving detailed information about each node.

---

## 3. ASTMarkerJava

**Purpose:** Annotate AST nodes containing vulnerability-related keywords or risky API usages.

---

## 4. CallGraphBuilderJava

**Purpose:** Construct a call graph from method invocations within Java AST to support vulnerability slicing.

**Python Implementation:**
"""
```python
from collections import defaultdict

class CallGraphBuilderJava:
    """
    Constructs call graph from method invocations in Java AST.
    """

    def __init__(self):
        self.call_graph = defaultdict(set)

    def build_call_graph(self, ast_tree):
        for path, node in ast_tree.filter(javalang.tree.MethodDeclaration):
            method_name = node.name
            for child in node.filter(javalang.tree.MethodInvocation):
                invocation = child[1]
                invoked_method = invocation.member
                self.call_graph[method_name].add(invoked_method)

    def forward_slice(self, entry_methods):
        visited = set()
        stack = list(entry_methods)
        while stack:
            current = stack.pop()
            if current not in visited:
                visited.add(current)
                stack.extend(self.call_graph.get(current, []))
        return visited

    def backward_slice(self, target_methods):
        reversed_graph = defaultdict(set)
        for caller, callees in self.call_graph.items():
            for callee in callees:
                reversed_graph[callee].add(caller)

        visited = set()
        stack = list(target_methods)
        while stack:
            current = stack.pop()
            if current not in visited:
                visited.add(current)
                stack.extend(reversed_graph.get(current, []))
        return visited

    def print_call_graph(self):
        for method, invocations in self.call_graph.items():
            print(f"{method} calls: {', '.join(invocations)}")

# Example usage
if __name__ == "__main__":
    parser = JavaASTParser("Example.java")
    graph_builder = CallGraphBuilderJava()
    graph_builder.build_call_graph(parser.ast_tree)
    graph_builder.print_call_graph()

    entry_methods = ['main']
    forward_methods = graph_builder.forward_slice(entry_methods)
    print("Forward slice from 'main':", forward_methods)

    target_methods = ['executeQuery']
    backward_methods = graph_builder.backward_slice(target_methods)
    print("Backward slice to 'executeQuery':", backward_methods)
```
