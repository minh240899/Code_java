import pandas as pd
import ast
import re
from VocabularyManagerJava import VocabularyManagerJava

MARKED_CSV = "marked_methods.csv"
VOCAB_BASE = "vocabUpdate.json"
VOCAB_OUT  = "vocabUpdate_final.json"

def is_good_keyword(kw: str) -> bool:
    if not kw or not isinstance(kw, str):
        return False
    kw = kw.strip()
    # Chỉ giữ tên hàm/biến/class Java, không phải literal
    if kw.startswith('"') or kw.startswith("'"):
        return False
    if len(kw) > 40 or " " in kw or kw.count("=") > 2:
        return False
    if kw.lower().startswith("select ") or kw.lower().startswith("insert ") or kw.lower().startswith("update "):
        return False
    # Tên hàm/biến/class Java hoặc có chấm (getOutputStream, doPrivileged, File.getCanonicalPath)
    if not re.match(r"^[a-zA-Z_][a-zA-Z0-9_\.]*$", kw):
        return False
    return True

# 1. Load file marked_methods.csv
df = pd.read_csv(MARKED_CSV)
all_keywords = set()
for kws in df["marked_keywords"]:
    try:
        if isinstance(kws, str) and kws.startswith("["):
            kws_list = ast.literal_eval(kws)
            all_keywords.update([str(kw).strip() for kw in kws_list])
        elif isinstance(kws, str) and kws.strip():
            all_keywords.add(kws.strip())
    except Exception as e:
        continue

# 2. Lọc chỉ lấy keyword đẹp
good_keywords = set(kw for kw in all_keywords if is_good_keyword(kw))
print(f"Tổng số keyword bị mark: {len(all_keywords)}")
print(f"  → Số keyword tốt sẽ update vào vocab: {len(good_keywords)}")
# print(sorted(good_keywords))  # debug nếu muốn

# 3. Load vocab base
vocab = VocabularyManagerJava()
vocab.load_vocab(VOCAB_BASE)

# 4. Update vocab với keyword mới
idx = max(vocab.token_to_idx.values()) + 1
new_added = 0
for kw in good_keywords:
    if kw not in vocab.token_to_idx and idx < vocab.max_vocab:
        vocab.token_to_idx[kw] = idx
        vocab.idx_to_token[idx] = kw
        idx += 1
        new_added += 1

vocab._is_built = True
vocab.save_vocab(VOCAB_OUT)
print(f"\n✅ Đã update vocab: thêm {new_added} keyword từ marker vào {VOCAB_OUT} (tổng vocab: {len(vocab)}).")
