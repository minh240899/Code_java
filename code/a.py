import pandas as pd
import re
from collections import Counter

# Đọc dataset
df = pd.read_csv('datanhe.csv')

# Lọc theo CWE-89
cwe_target = "CWE-287"
df_cwe89 = df[df['cwe_id'] == cwe_target]

def extract_identifiers(diff):
    """Trích xuất các identifier từ diff."""
    keywords = []
    if pd.isna(diff):
        return keywords
    for line in diff.split('\n'):
        if line.startswith('+') or line.startswith('-'):
            code_line = line[1:].strip()
            # Lấy cả object.method
            matches = re.findall(r'\b[A-Za-z_][A-Za-z0-9_\.]*\b', code_line)
            keywords += matches
    return keywords

# Trích xuất keyword cho toàn bộ diff của CWE-89
all_keywords = []
for diff in df_cwe89['diff']:
    all_keywords.extend(extract_identifiers(diff))

# Thống kê tần suất
kw_counter = Counter(all_keywords)

# Chuyển sang DataFrame để xuất file
kw_df = pd.DataFrame(kw_counter.items(), columns=['keyword', 'freq'])
kw_df = kw_df.sort_values(by='freq', ascending=False)

# Xuất ra file CSV
output_file = 'keywords_CWE-287.csv'
kw_df.to_csv(output_file, index=False, encoding='utf-8')
print(f"Đã xuất danh sách từ khóa CWE-89 ra file: {output_file}")
