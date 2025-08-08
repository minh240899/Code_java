import os
import json
from JavaASTPareser import JavaASTParser, ast_to_dict_full

INPUT_DIR = "output_java_files"
OUTPUT_JSONL = "asts.jsonl"

def wrap_method(code_str):
    if "class" not in code_str:
        return "public class DummyWrapper {\n" + code_str + "\n}"
    return code_str

def parse_all_wrapped_methods(input_dir, output_jsonl):
    with open(output_jsonl, "w", encoding="utf-8") as out_f:
        for filename in os.listdir(input_dir):
            if not filename.endswith(".java"):
                continue

            file_path = os.path.join(input_dir, filename)
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    raw_code = f.read()

                wrapped_code = wrap_method(raw_code)
                parser = JavaASTParser(source_code_str=wrapped_code)

                if parser.ast_tree is None:
                    print(f"⛔ AST parse fail: {filename}")
                    continue

                ast_dict = ast_to_dict_full(parser.ast_tree)
                out = {
                    "filename": filename,
                    "ast": ast_dict
                }
                out_f.write(json.dumps(out, ensure_ascii=False) + "\n")
                print(f"✅ Parsed: {filename}")

            except Exception as e:
                print(f"❌ Error parsing {filename}: {e}")

    print(f"\n📦 Đã lưu toàn bộ AST vào: {output_jsonl}")

if __name__ == "__main__":
    parse_all_wrapped_methods(INPUT_DIR, OUTPUT_JSONL)
