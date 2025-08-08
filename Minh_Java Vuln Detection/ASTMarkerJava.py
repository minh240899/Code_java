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

**Python Implementation:**
"""
```python
class ASTMarkerJava:
    """
    Marks AST nodes containing keywords indicating vulnerabilities or risky API usage.
    """

    def __init__(self, vuln_dict):
        self.vuln_dict = vuln_dict
        self.marked_nodes = []

    def mark_vulnerable_nodes(self, ast_tree):
        for path, node in ast_tree:
            node_repr = str(node)
            for vuln_type, keywords in self.vuln_dict.vuln_keywords.items():
                for keyword in keywords:
                    if keyword in node_repr:
                        self.marked_nodes.append((node, vuln_type, keyword))

    def get_marked_nodes(self):
        return self.marked_nodes

    def print_marked_nodes(self):
        for node, vuln_type, keyword in self.marked_nodes:
            print(f"Vulnerability Type: {vuln_type}, Keyword: {keyword}, Node: {node}")

# Example usage
if __name__ == "__main__":
    vuln_dict = VulnerabilityDictionaryJava()
    parser = JavaASTParser("Example.java")
    marker = ASTMarkerJava(vuln_dict)
    marker.mark_vulnerable_nodes(parser.ast_tree)
    marker.print_marked_nodes()
```