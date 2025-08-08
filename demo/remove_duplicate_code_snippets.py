import pandas as pd

# 📥 Đường dẫn tới file CSV gốc
INPUT_CSV = "cleaned_filtered_methods.csv"
# 📤 Đường dẫn file sau khi loại bỏ trùng lặp
OUTPUT_CSV = "cleaned_unique_methods.csv"

# 1. Đọc file CSV
df = pd.read_csv(INPUT_CSV)

# 2. Xác định các dòng có `code_snippet` bị trùng (loại bỏ tất cả bản sao)
duplicated_mask = df.duplicated(subset=["code_snippet"], keep=False)
df_unique = df[~duplicated_mask].reset_index(drop=True)

# 3. Ghi ra file mới
df_unique.to_csv(OUTPUT_CSV, index=False, encoding='utf-8')

# 4. In thông tin thống kê
print(f"Tổng số dòng ban đầu   : {len(df)}")
print(f"Số dòng sau khi lọc    : {len(df_unique)}")
print(f"✅ File đã được lưu tại: {OUTPUT_CSV}")
import pandas as pd

# ⚙️ Cấu hình giới hạn
MIN_LINES = 3
MAX_LINES = 300
MIN_CHARS = 100
MAX_CHARS = 10000

# 📥 File đầu vào và 📤 đầu ra
INPUT_CSV = "cleaned_filtered_methods.csv"
OUTPUT_CSV = "cleaned_unique_reasonable_methods.csv"

# 1. Đọc file
df = pd.read_csv(INPUT_CSV)

# 2. Loại bỏ các dòng bị trùng code_snippet hoàn toàn
duplicated_mask = df.duplicated(subset=["code_snippet"], keep=False)
df = df[~duplicated_mask].copy()

# 3. Tính độ dài code
df["n_lines"] = df["code_snippet"].astype(str).apply(lambda x: x.count('\n') + 1)
df["n_chars"] = df["code_snippet"].astype(str).apply(len)

# 4. Lọc theo tiêu chí độ dài
df_filtered = df[
    (df["n_lines"] >= MIN_LINES) &
    (df["n_lines"] <= MAX_LINES) &
    (df["n_chars"] >= MIN_CHARS) &
    (df["n_chars"] <= MAX_CHARS)
].reset_index(drop=True)

# 5. Xuất ra file
df_filtered.to_csv(OUTPUT_CSV, index=False, encoding='utf-8')

# 6. In thống kê
print(f"Tổng dòng ban đầu          : {len(df)}")
print(f"Sau khi lọc độ dài & trùng : {len(df_filtered)}")
print(f"✅ Đã lưu file: {OUTPUT_CSV}")
