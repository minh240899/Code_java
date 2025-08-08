import pandas as pd
import ast

# Đọc lại file kết quả marker
df_marked = pd.read_csv("marked_methods.csv")

# Tập hợp toàn bộ keyword bị mark (có thể là list dạng string nên cần ast.literal_eval)
all_keywords = set()
for kws in df_marked["marked_keywords"]:
    try:
        # Nếu là chuỗi list, convert thành list Python
        if isinstance(kws, str) and kws.startswith("["):
            kws_list = ast.literal_eval(kws)
            all_keywords.update([str(kw).strip().lower() for kw in kws_list])
        elif isinstance(kws, str) and kws.strip():
            all_keywords.add(kws.strip().lower())
    except Exception as e:
        continue  # Bỏ qua lỗi parse

print(f"Tổng số keyword bị mark unique: {len(all_keywords)}")
from VocabularyManagerJava import VocabularyManagerJava
def is_good_keyword(kw: str) -> bool:
    # Chỉ giữ tên hàm, API hoặc identifier, bỏ literal/string dài, message, code
    if not kw or not isinstance(kw, str):
        return False
    kw = kw.strip()
    # Tên hàm/biến/class Java (bỏ literal string hoặc keyword rác)
    if kw.startswith('"') or kw.startswith("'"):
        return False
    if len(kw) > 40 or " " in kw or kw.count("=") > 2:
        return False
    if kw.lower().startswith("select ") or kw.lower().startswith("insert ") or kw.lower().startswith("update "):
        return False
    if not re.match(r"^[a-zA-Z_][a-zA-Z0-9_\.]*$", kw):
        return False
    return True

# Khi update vocab:
good_keywords = set(kw for kw in all_keywords if is_good_keyword(kw))
print("Tổng số keyword tốt để update vocab:", len(good_keywords))

vocab = VocabularyManagerJava()
vocab.load_vocab("vocabUpdate.json")

idx = max(vocab.token_to_idx.values()) + 1
new_added = 0
for kw in all_keywords:
    if kw not in vocab.token_to_idx and idx < vocab.max_vocab:
        vocab.token_to_idx[kw] = idx
        vocab.idx_to_token[idx] = kw
        idx += 1
        new_added += 1

vocab._is_built = True
vocab.save_vocab("vocabUpdate_final.json")
print(f"✅ Đã update vocab: thêm {new_added} keyword từ marker (tổng vocab: {len(vocab)}).")
