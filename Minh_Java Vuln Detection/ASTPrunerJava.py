"""
# Java Code Vulnerability Detection Pipeline

---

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

---
"""
## 5. ASTPrunerJava

**Purpose:** Extract a pruned AST containing only relevant methods and classes identified from slicing.

**Python Implementation:**

```python
class ASTPrunerJava:
    """
    Prunes the AST to retain only relevant methods and their enclosing classes.
    """

    def __init__(self, full_classes, relevant_methods):
        self.full_classes = full_classes
        self.relevant_methods = set(relevant_methods)
        self.pruned_classes = []

    def prune_ast(self):
        for class_node in self.full_classes:
            pruned_methods = [m for m in class_node.methods if m.name in self.relevant_methods]
            if pruned_methods:
                # Create a shallow copy with only relevant methods
                pruned_class = class_node
                pruned_class.methods = pruned_methods
                self.pruned_classes.append(pruned_class)

    def get_pruned_methods(self):
        methods = []
        for cls in self.pruned_classes:
            methods.extend(cls.methods)
        return methods

    def print_pruned_ast(self):
        for cls in self.pruned_classes:
            print(f"Class: {cls.name}")
            for method in cls.methods:
                print(f"  Method: {method.name}")

# Example usage
if __name__ == "__main__":
    parser = JavaASTParser("Example.java")
    relevant_methods = ["main", "executeQuery"]
    pruner = ASTPrunerJava(parser.get_classes(), relevant_methods)
    pruner.prune_ast()
    pruner.print_pruned_ast()
```
