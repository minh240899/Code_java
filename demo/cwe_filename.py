import pandas as pd
import os
import re

# ======== CẤU HÌNH ========
INPUT_CSV = "cleaned_unique_reasonable_methods.csv"
OUTPUT_DIR = "output_java_files"

# Tạo thư mục nếu chưa tồn tại
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ======== HÀM TIỆN ÍCH ========
def sanitize_filename(s):
    # Xóa ký tự đặc biệt và rút gọn độ dài
    s = re.sub(r'[^\w\-_.]', '_', str(s))
    return s[:150]

# ======== XỬ LÝ CSV ========
df = pd.read_csv(INPUT_CSV)

for idx, row in df.iterrows():
    label = row.get("label", "unknown")
    cve_id = row.get("cve_id", "NA")
    method_name = row.get("method_name", f"method_{idx}")
    code = row.get("code_snippet", "")

    # Tên file: label_cveid_methodname.java
    filename = f"{label}_{cve_id}_{method_name}.java"
    filename = sanitize_filename(filename)

    output_path = os.path.join(OUTPUT_DIR, filename)

    try:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(code.strip() + "\n")
        print(f"✅ Saved: {output_path}")
    except Exception as e:
        print(f"❌ Error saving {filename}: {e}")
