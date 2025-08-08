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

**Python Implementation:**
"""
```python
import re
import keyword

class CodeTokenizerJava:
    """
    Tokenizes Java source code and normalizes identifiers.
    """

    def __init__(self):
        self.token_sequences = []
        self.identifier_map = {}
        self.var_counter = 0
        self.func_counter = 0

    def tokenize(self, java_code):
        # Basic tokenizer based on word and operator boundaries
        tokens = re.findall(r"\b\w+\b|[^\s\w]", java_code)
        self.token_sequences.append(tokens)
        return tokens

    def normalize_identifiers(self, tokens):
        normalized = []
        for tok in tokens:
            if keyword.iskeyword(tok) or tok in ["int", "String", "public", "class", "void"]:
                normalized.append(tok)
            elif re.match(r"^[a-zA-Z_][a-zA-Z0-9_]*$", tok):
                if tok not in self.identifier_map:
                    if tok[0].isupper():  # likely a class or type
                        self.identifier_map[tok] = f"Type_{len(self.identifier_map)}"
                    elif tok.endswith("()"):  # likely a method
                        self.identifier_map[tok] = f"func_{self.func_counter}"
                        self.func_counter += 1
                    else:
                        self.identifier_map[tok] = f"var_{self.var_counter}"
                        self.var_counter += 1
                normalized.append(self.identifier_map[tok])
            else:
                normalized.append(tok)
        return normalized

    def get_token_sequences(self):
        return self.token_sequences

# Example usage
if __name__ == "__main__":
    java_code = """
    public class HelloWorld {
        public static void main(String[] args) {
            String message = "Hello, World!";
            System.out.println(message);
        }
    }
    """

    tokenizer = CodeTokenizerJava()
    tokens = tokenizer.tokenize(java_code)
    normalized = tokenizer.normalize_identifiers(tokens)
    print("Original Tokens:", tokens)
    print("Normalized Tokens:", normalized)
```
