import pandas as pd
from pathlib import Path
from VocabularyManagerJava import VocabularyManagerJava

# B1: Load vocab cũ
vocab = VocabularyManagerJava()
vocab.load_vocab("vocabUpdate.json")
print("Vocab trước update:", len(vocab))

# B2: Đọc các file keyword/freq mới (bạn có thể thêm nhiều file)
important_tokens = set()
for file in [
    "keywords_CWE-22.csv",
    "keywords_CWE-74.csv",
    "keywords_CWE-287.csv",
    "keywords_CWE-352.csv",
    "keywords_CWE-502.csv",
    "keywords_CWE-611.csv",
    "keywords_CWE-668.csv",
    "keywords_CWE-918.csv",
    "keywords_cwe79.csv",
    "keywords_cwe89.csv"
    
    # ... thêm các file khác nếu cần
]:
    df = pd.read_csv(file)
    important_tokens.update(df["keyword"].astype(str).tolist())

# B3: Update vào vocab, không lọc freq nữa (giữ lại mọi token quan trọng đã tổng hợp)
vocab.update_vocab_with_important_tokens(list(important_tokens))
print("Vocab sau update:", len(vocab))

# B4: Lưu lại vocab mới
vocab.save_vocab("vocabUpdate1.json")
print("Đã lưu vocab mới với các keyword từ marker/freq file.")

# --- Nếu muốn encode lại code hoặc kiểm tra
# ... load code, tokenize, encode như pipeline cũ
