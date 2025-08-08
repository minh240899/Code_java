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

---

## 11. LSTMModelJava

**Purpose:** Sequence modeling of tokenized Java code using LSTM for vulnerability detection.

---

## 12. SelfAttentionModelJava

**Purpose:** Use multi-head self-attention to capture long-range dependencies in token sequences.

**Architecture:**

```
TokenEmbedding → MultiHeadSelfAttention × N → Output
```

**Python (PyTorch) Implementation:**

"""
```python
import torch
import torch.nn as nn

class SelfAttentionModelJava(nn.Module):
    def __init__(self, vocab_size, embed_dim, num_heads, num_layers, output_dim, padding_idx=0):
        super(SelfAttentionModelJava, self).__init__()
        self.embedding = nn.Embedding(vocab_size, embed_dim, padding_idx=padding_idx)
        encoder_layer = nn.TransformerEncoderLayer(d_model=embed_dim, nhead=num_heads, batch_first=True)
        self.encoder = nn.TransformerEncoder(encoder_layer, num_layers=num_layers)
        self.classifier = nn.Linear(embed_dim, output_dim)

    def forward(self, input_ids):
        embedded = self.embedding(input_ids)  # (batch, seq_len, embed_dim)
        encoded = self.encoder(embedded)      # (batch, seq_len, embed_dim)
        pooled = encoded.mean(dim=1)          # simple average pooling over tokens
        return self.classifier(pooled)        # (batch, output_dim)

# Example usage
if __name__ == "__main__":
    model = SelfAttentionModelJava(vocab_size=30000, embed_dim=128, num_heads=8, num_layers=2, output_dim=2)
    dummy_input = torch.randint(0, 30000, (4, 20))  # batch of 4 sequences
    output = model(dummy_input)
    print("Logits shape:", output.shape)  # Expected: (4, 2)
```
