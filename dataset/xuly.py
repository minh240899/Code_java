import pandas as pd
import ast

# === BƯỚC 1: Đọc file ===
CSV_IN = "filtered_datanhe.csv"
df = pd.read_csv(CSV_IN)

# === BƯỚC 2: Tách dòng code bị xóa từ diff_parsed ===
deleted_lines = []

for idx, row in df.iterrows():
    try:
        # Chuyển chuỗi thành dict
        diff_obj = ast.literal_eval(row["diff_parsed"])
        deleted = diff_obj.get("deleted", [])
        for _, code_line in deleted:
            deleted_lines.append(code_line.strip())
    except Exception as e:
        continue  # bỏ qua lỗi parse

# === BƯỚC 3: Lưu ra file để gửi bạn kiểm ===
with open("deleted_lines.txt", "w", encoding="utf-8") as f:
    for line in deleted_lines:
        f.write(line + "\n")

print(f"✅ Trích xuất xong {len(deleted_lines)} dòng code bị xóa → saved in deleted_lines.txt")
