
# Java Code Vulnerability Detection Pipeline

This document outlines classes and architectural logic for detecting vulnerabilities in Java code, using methods analogous to the provided Solidity smart contract analysis pipeline.


## 1. VulnerabilityDictionaryJava

**Purpose:** Maintain mappings between Java vulnerabilities (e.g., SQL injection, XSS, resource leaks) and relevant code keywords or API calls.

---

## 2. JavaASTParser

**Purpose:** Generate Abstract Syntax Trees (AST) from Java source files using JavaParser while preserving detailed information about each node.

**Python Implementation:**
"""

```python
import javalang
from pathlib import Path

class JavaASTParser:
    """
    Parses Java files into detailed AST nodes.
    """

    def __init__(self, java_file):
        self.java_file = java_file
        self.ast_tree = None
        self.classes = []
        self.methods = []

        self._generate_ast()
        self._extract_classes_methods()

    def _generate_ast(self):
        try:
            with open(self.java_file, 'r') as file:
                source_code = file.read()
            self.ast_tree = javalang.parse.parse(source_code)
        except Exception as e:
            raise RuntimeError(f"Error generating AST: {e}")

    def _extract_classes_methods(self):
        for path, node in self.ast_tree.filter(javalang.tree.ClassDeclaration):
            self.classes.append(node)
            for method in node.methods:
                self.methods.append(method)

    def get_classes(self):
        """Return detailed class nodes."""
        return self.classes

    def get_methods(self):
        """Return detailed method nodes."""
        return self.methods

    def print_ast_structure(self, max_levels=3):
        """Print class and method structures up to specified depth."""
        for class_node in self.classes:
            print(f"Class: {class_node.name}")
            for method in class_node.methods:
                print(f"  Method: {method.name}")
                if max_levels > 2:
                    for statement in method.body:
                        print(f"    Statement: {type(statement).__name__}")

# Example usage
if __name__ == "__main__":
    ast_parser = JavaASTParser("Example.java")
    print(f"Found {len(ast_parser.get_classes())} classes.")
    print(f"Found {len(ast_parser.get_methods())} methods.")
    ast_parser.print_ast_structure()
```