# Java Code Vulnerability Detection Pipeline

This document outlines classes and architectural logic for detecting vulnerabilities in Java code, using methods analogous to the provided Solidity smart contract analysis pipeline.

---

## 1. VulnerabilityDictionaryJava

**Purpose:** Maintain mappings between Java vulnerabilities (e.g., SQL injection, XSS, resource leaks) and relevant code keywords or API calls.

**Key Methods:**

* `get_keywords(vulnerability_type)`
* `add_vulnerability(vuln_type, keywords)`
* `all_vulnerabilities()`
* `all_keywords()`

---

## 2. JavaASTParser

**Purpose:** Generate Abstract Syntax Trees (AST) from Java source files using JavaParser or Eclipse JDT.

**Key Methods:**

* `generate_ast(source_code)`
* `extract_classes_methods()`
* `get_classes()`
* `get_methods()`
* `print_ast_structure()`

---

## 3. ASTMarkerJava

**Purpose:** Annotate AST nodes containing vulnerability-related keywords or risky API usages.

**Key Methods:**

* `mark_vulnerable_nodes(ast)`
* `get_marked_nodes()`
* `print_marked_nodes()`

---

## 4. CallGraphBuilderJava

**Purpose:** Construct a call graph from method invocations within Java AST to support vulnerability slicing.

**Key Methods:**

* `build_call_graph(ast)`
* `forward_slice(entry_methods)`
* `backward_slice(target_methods)`
* `print_call_graph()`

---

## 5. ASTPrunerJava

**Purpose:** Extract a pruned AST containing only relevant methods and classes identified from slicing.

**Key Methods:**

* `prune_ast()`
* `get_pruned_methods()`
* `print_pruned_ast()`

---

## 6. CodeTokenizerJava

**Purpose:** Tokenize Java source code or AST nodes; normalize identifiers for ML modeling.

**Key Methods:**

* `tokenize(java_code)`
* `normalize_identifiers(tokens)`
* `get_token_sequences()`

---

## 7. VocabularyManagerJava

**Purpose:** Maintain a consistent vocabulary with wildcard mapping for Java code tokens.

**Key Methods:**

* `update_vocab(token_lists)`
* `replace_tokens_with_wildcards(token_list)`
* `save_vocab()`

---

## 8. ASTTreeBuilderJava

**Purpose:** Build structured hierarchical tree representations from pruned Java ASTs.

**Key Methods:**

* `build_tree()`
* `pretty_print_tree()`

---

## 9. TokenEmbeddingJava

**Purpose:** Generate embeddings for tokenized Java code suitable for LSTM or attention-based models.

**ML Pipeline:**

```
output = embedding_layer(input_tokens)
```

---

## 10. TreeEmbeddingJava

**Purpose:** Create embeddings for AST tree nodes using type, name, and depth information.

**Key Methods:**

* `forward(type_ids, name_ids, depth_ids)`
* `flatten_tree_to_indices(root)`

---

## 11. LSTMModelJava

**Purpose:** Sequence modeling of tokenized Java code using LSTM for vulnerability detection.

**Architecture:**

```
TokenEmbedding → LSTM → Classifier
```

---

## 12. SelfAttentionModelJava

**Purpose:** Use multi-head self-attention to capture long-range dependencies in token sequences.

**Architecture:**

```
TokenEmbedding → MultiHeadSelfAttention × N → Output
```

---

## 13. GraphAttentionNetworkJava

**Purpose:** Model AST structures using Graph Attention Network (GAT) principles to enhance vulnerability detection.

**Architecture:**

```
TreeEmbedding → GraphAttentionLayer × N → Output
```

---

## 14. BilinearAttentionModelJava

**Purpose:** Employ bilinear self-attention to enhance representation power for Java code.

**Architecture:**

```
TokenEmbedding → BilinearSelfAttention × N → Output
```

---

## Pipeline Logic

1. **Define vulnerability dictionary** for Java.
2. **Parse Java source code** into ASTs.
3. **Mark AST nodes** with vulnerability indicators.
4. **Build call graphs** and perform slicing.
5. **Prune AST** to retain only relevant code.
6. **Tokenize and normalize Java code**.
7. **Manage vocabulary** with wildcard tokens.
8. **Construct AST trees** for tree-based models.
9. **Embed tokens and trees** for neural models.
10. **Predict vulnerabilities** with various deep learning architectures.
