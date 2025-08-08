import pandas as pd
import json
from VocabularyManagerJava import VocabularyManagerJava

# Load vocab đã build
vocab = VocabularyManagerJava()
vocab.load_vocab("vocabUpdate.json")

# Đọc file CSV đã có cột token_indices
df = pd.read_csv("final_tokenized_methods.csv")

with open("token_vectors_count.jsonl", "w", encoding="utf-8") as out_f:
    for idx, row in df.iterrows():
        indices = row["token_indices"]
        if isinstance(indices, str):
            try:
                token_ids = json.loads(indices)
            except Exception:
                token_ids = eval(indices)
        else:
            token_ids = indices
        tokens = vocab.decode(token_ids)
        out_f.write(f"{len(tokens)} {json.dumps(tokens, ensure_ascii=False)}\n")

print("Đã xuất file token_vectors_count.jsonl (mỗi dòng: số lượng token, vector token)")