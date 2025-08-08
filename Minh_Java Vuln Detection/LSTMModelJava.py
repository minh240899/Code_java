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

**Architecture:**

```
TokenEmbedding → LSTM → Classifier
```

**Python (PyTorch) Implementation:**

"""
```python
import torch
import torch.nn as nn

class LSTMModelJava(nn.Module):
    def __init__(self, vocab_size, embed_dim, hidden_dim, output_dim, padding_idx=0):
        super(LSTMModelJava, self).__init__()
        self.embedding = nn.Embedding(vocab_size, embed_dim, padding_idx=padding_idx)
        self.lstm = nn.LSTM(embed_dim, hidden_dim, batch_first=True, bidirectional=True)
        self.classifier = nn.Linear(hidden_dim * 2, output_dim)

    def forward(self, input_ids):
        embedded = self.embedding(input_ids)  # (batch, seq_len, embed_dim)
        lstm_out, _ = self.lstm(embedded)     # (batch, seq_len, hidden_dim*2)
        # Use last timestep from both directions
        pooled = torch.cat((lstm_out[:, -1, :self.lstm.hidden_size],
                            lstm_out[:, 0, self.lstm.hidden_size:]), dim=-1)
        logits = self.classifier(pooled)      # (batch, output_dim)
        return logits

# Example usage
if __name__ == "__main__":
    model = LSTMModelJava(vocab_size=30000, embed_dim=128, hidden_dim=64, output_dim=2)
    dummy_input = torch.randint(0, 30000, (4, 20))  # batch of 4 sequences, each 20 tokens long
    output = model(dummy_input)
    print("Logits shape:", output.shape)  # Expected: (4, 2)
```
