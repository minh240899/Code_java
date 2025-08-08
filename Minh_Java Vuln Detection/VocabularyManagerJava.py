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

**Python Implementation:**
"""
```python
import json

class VocabularyManagerJava:
    """
    Maintains and updates a fixed-size vocabulary with wildcard mappings for Java tokens.
    """

    def __init__(self, max_vocab_size=30000):
        self.max_vocab_size = max_vocab_size
        self.token_to_wildcard = {}
        self.next_index = 0

    def update_vocab(self, token_lists):
        for tokens in token_lists:
            for token in tokens:
                if token not in self.token_to_wildcard:
                    if self.next_index < self.max_vocab_size:
                        wildcard = f"token_{self.next_index:05d}"
                        self.token_to_wildcard[token] = wildcard
                        self.next_index += 1

    def replace_tokens_with_wildcards(self, token_list):
        return [self.token_to_wildcard.get(token, "<UNK>") for token in token_list]

    def save_vocab(self, filepath="vocab.json"):
        with open(filepath, "w") as f:
            json.dump(self.token_to_wildcard, f, indent=2)

# Example usage
if __name__ == "__main__":
    tokens = [["System", "out", "println", "message"], ["int", "x", "=", "5"]]
    vocab_mgr = VocabularyManagerJava()
    vocab_mgr.update_vocab(tokens)
    replaced = vocab_mgr.replace_tokens_with_wildcards(tokens[0])
    print("Replaced tokens:", replaced)
    vocab_mgr.save_vocab()
```
