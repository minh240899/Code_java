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

---

## 9. TokenEmbeddingJava

**Purpose:** Generate embeddings for tokenized Java code suitable for LSTM or attention-based models.

---

## 10. TreeEmbeddingJava

**Purpose:** Create embeddings for AST tree nodes using type, name, and depth information.

**Python (PyTorch) Implementation:**
"""
```python
import torch
import torch.nn as nn

class TreeEmbeddingJava(nn.Module):
    """
    Embeds AST tree nodes by combining type, name, and depth embeddings.
    """
    def __init__(self, type_vocab_size, name_vocab_size, max_depth, embed_dim):
        super(TreeEmbeddingJava, self).__init__()
        self.type_embed = nn.Embedding(type_vocab_size, embed_dim)
        self.name_embed = nn.Embedding(name_vocab_size, embed_dim)
        self.depth_embed = nn.Embedding(max_depth + 1, embed_dim)

    def forward(self, type_ids, name_ids, depth_ids):
        # Shape: (batch_size, seq_len)
        type_vecs = self.type_embed(type_ids)
        name_vecs = self.name_embed(name_ids)
        depth_vecs = self.depth_embed(depth_ids)
        return type_vecs + name_vecs + depth_vecs  # (batch, seq_len, embed_dim)

    def flatten_tree_to_indices(self, root, name_to_idx, type_to_idx, max_seq_len=512):
        type_ids, name_ids, depth_ids = [], [], []

        def traverse(node, depth):
            if len(type_ids) >= max_seq_len:
                return
            t_idx = type_to_idx.get(node.node_type, 0)
            n_idx = name_to_idx.get(node.name, 0) if node.name else 0
            type_ids.append(t_idx)
            name_ids.append(n_idx)
            depth_ids.append(min(depth, self.depth_embed.num_embeddings - 1))
            for child in node.children:
                traverse(child, depth + 1)

        traverse(root, depth=0)
        return torch.tensor(type_ids), torch.tensor(name_ids), torch.tensor(depth_ids)

# Example usage
if __name__ == "__main__":
    model = TreeEmbeddingJava(type_vocab_size=50, name_vocab_size=30000, max_depth=20, embed_dim=128)
    # You would use flatten_tree_to_indices() to prepare input tensors for model.forward()
```
