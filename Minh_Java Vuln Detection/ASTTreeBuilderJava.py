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

## 5. ASTPrunerJava

**Purpose:** Extract a pruned AST containing only relevant methods and classes identified from slicing.

---

## 6. CodeTokenizerJava

**Purpose:** Tokenize Java source code or AST nodes; normalize identifiers for ML modeling.

---

## 7. VocabularyManagerJava

**Purpose:** Maintain a consistent vocabulary with wildcard mapping for Java code tokens.

---

## 8. ASTTreeBuilderJava

**Purpose:** Build structured hierarchical tree representations from pruned Java ASTs.

**Python Implementation:**
"""
```python
class ASTTreeNode:
    def __init__(self, node_type, name=None, children=None):
        self.node_type = node_type
        self.name = name
        self.children = children if children is not None else []

    def add_child(self, child):
        self.children.append(child)

    def __repr__(self):
        return f"{self.node_type}({self.name})"

class ASTTreeBuilderJava:
    """
    Builds hierarchical tree structure from pruned Java AST.
    """

    def __init__(self, pruned_classes):
        self.pruned_classes = pruned_classes
        self.root_nodes = []

    def build_tree(self):
        for cls in self.pruned_classes:
            class_node = ASTTreeNode("Class", name=cls.name)
            for method in cls.methods:
                method_node = ASTTreeNode("Method", name=method.name)
                if method.body:
                    for stmt in method.body:
                        stmt_type = type(stmt).__name__
                        stmt_node = ASTTreeNode(stmt_type)
                        method_node.add_child(stmt_node)
                class_node.add_child(method_node)
            self.root_nodes.append(class_node)
        return self.root_nodes

    def pretty_print_tree(self, indent=2):
        def recurse(node, level):
            print(" " * (indent * level) + f"{node.node_type}: {node.name if node.name else ''}")
            for child in node.children:
                recurse(child, level + 1)

        for root in self.root_nodes:
            recurse(root, 0)

# Example usage
if __name__ == "__main__":
    parser = JavaASTParser("Example.java")
    relevant_methods = ["main", "executeQuery"]
    pruner = ASTPrunerJava(parser.get_classes(), relevant_methods)
    pruner.prune_ast()

    builder = ASTTreeBuilderJava(pruner.pruned_classes)
    builder.build_tree()
    builder.pretty_print_tree()
```
