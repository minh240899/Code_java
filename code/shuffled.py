import pandas as pd

# Đọc file gốc
df = pd.read_csv("final_tokenized_methods.csv")

# Trộn lộn xộn (shuffle) với seed cố định để reproducible nếu muốn
df_shuffled = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Ghi lại file mới
df_shuffled.to_csv("shuffled_final_tokenized_methods.csv", index=False)

print("Đã lưu file shuffled_final_tokenized_methods.csv")
