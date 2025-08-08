import pandas as pd
from collections import Counter
from CodeTokenizerJava import CodeTokenizerJava

# ========== CẤU HÌNH ==========
CSV_PATH = "datacwe.csv"          # Đường dẫn tới file bạn đã upload
TOP_PRINT = 100                   # In ra top 100 token phổ biến
MIN_FREQ = 1                      # Ngưỡng tần suất để giữ token

# ========== BƯỚC 1: ĐỌC & LỌC ==========
df = pd.read_csv(CSV_PATH)

# Giữ lại dòng label=1, có code_before và cwe_id
df = df[df["code_before"].notnull() & df["cwe_id"].notnull()]

# Chỉ giữ lại cột cần thiết cho việc tạo từ điển
df = df[["code_before", "cwe_id"]].reset_index(drop=True)

print(f"Số dòng sau lọc: {len(df)}")

# ========== BƯỚC 2: TOKENIZE ==========
tokenizer = CodeTokenizerJava()
all_tokens = []

for code in df["code_before"]:
    try:
        tokens = tokenizer.tokenize(str(code))
        all_tokens.extend(tokens)
    except Exception as e:
        print(f"Lỗi token hóa: {e}")

# ========== BƯỚC 3: ĐẾM TẦN SUẤT ==========
counter = Counter(all_tokens)

print(f"Tổng số token sau tokenize: {len(all_tokens)}")
print(f"Số lượng token duy nhất: {len(counter)}")

# In top token
print("\n🎯 Top token phổ biến:")
for tok, freq in counter.most_common(TOP_PRINT):
    print(f"{tok:<20} {freq}")

# ========== BƯỚC 4: TẠO VOCAB ==========
# (Chỉ giữ token có tần suất >= MIN_FREQ)
vocab = {tok: idx for idx, (tok, freq) in enumerate(counter.items()) if freq >= MIN_FREQ}

print(f"\n✅ Vocab tạo xong: {len(vocab)} tokens (freq >= {MIN_FREQ})")

# (Tuỳ chọn) Lưu vocab ra file
import json
with open("vocab_auto.json", "w", encoding="utf-8") as f:
    json.dump(vocab, f, indent=2, ensure_ascii=False)
