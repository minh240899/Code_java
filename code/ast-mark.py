import pandas as pd
from JavaASTParser import JavaASTParser
from VulnerabilityDictionary import VulnerabilityDictionaryJava
from ASTMarkerJava import ASTMarkerJava
def wrap_method_to_class(method_code: str) -> str:
    # Chỉ wrap nếu không có từ "class" trong code (tránh wrap lại)
    if "class" not in method_code:
        return "public class DummyWrapper {\n" + method_code + "\n}"
    return method_code

INPUT_CSV = "cleaned_filtered_methods.csv"
OUTPUT_CSV = "marked_methods.csv"

df = pd.read_csv(INPUT_CSV)
vuln_dict = VulnerabilityDictionaryJava()

all_results = []

for idx, row in df.iterrows():
    code = str(row["code_snippet"])
    code_wrapped = wrap_method_to_class(code)
    cwe = row.get("cwe", None)
    method_name = row.get("method_name", f"sample_{idx}")

    # Parse AST cho từng sample
    parser = JavaASTParser(source_code_str=code_wrapped)
    blocks = parser.get_top_level_blocks()

    sample_result = {
        "orig_index": idx,
        "method_name": method_name,
        "cwe": cwe,
        "num_blocks": len(blocks),
        "marked_keywords": [],
        "num_nodes_marked": 0,
        "marked_nodes": [],
        "has_vuln": 0  # 1 nếu có node bị mark, 0 nếu không
    }

    for block in blocks:
        marker = ASTMarkerJava(vuln_dict, source_lines=parser.source_code.splitlines())
        marker.mark_vulnerable_nodes_in_block(block)
        marked_nodes = marker.get_marked_nodes()
        if marked_nodes:
            sample_result["has_vuln"] = 1

        # Lưu keyword bị mark để update vocab
        marked_keywords = marker.get_marked_keywords() if hasattr(marker, "get_marked_keywords") else []
        sample_result["marked_keywords"].extend(marked_keywords)
        sample_result["num_nodes_marked"] += len(marked_nodes)
        # Có thể lưu node_type/name/line để debug sau
        for node, vuln_type, desc in marked_nodes:
            node_type = type(node).__name__
            node_name = getattr(node, 'name', getattr(node, 'member', getattr(node, 'value', 'N/A')))
            position = getattr(node, 'position', None)
            line = position.line if position else None
            sample_result["marked_nodes"].append({
                "node_type": node_type,
                "node_name": node_name,
                "line": line,
                "vuln_type": vuln_type,
                "desc": desc
            })

    all_results.append(sample_result)

    # Print/log từng sample nếu muốn theo dõi
    print(f"[{idx}] {method_name}: {sample_result['num_nodes_marked']} nodes marked, keywords: {sample_result['marked_keywords']}")

# Lưu lại toàn bộ kết quả ra CSV/JSONL (tùy nhu cầu)
result_df = pd.DataFrame(all_results)
result_df.to_csv(OUTPUT_CSV, index=False)
print(f"\n[OK] Đã chạy marker trên toàn bộ {len(df)} samples, kết quả lưu vào: {OUTPUT_CSV}")
