import javalang.tree
import os
import json

class JavaASTParser:
    """
    Parse Java source file to AST (javalang), export fully detailed AST (no info loss!).
    """
    def __init__(self, java_file_path=None, source_code_str=None):
        self.java_file_path = java_file_path
        self.source_code = source_code_str if source_code_str else ""
        self.ast_tree = None

        if self.source_code:
            self._parse_code()
        elif java_file_path:
            self._parse_file()

    def get_top_level_methods(self):
        methods = []
        if self.ast_tree and hasattr(self.ast_tree, "types"):
            for type_decl in self.ast_tree.types:
                if hasattr(type_decl, "body"):
                    for member in type_decl.body:
                        if isinstance(member, javalang.tree.MethodDeclaration):
                            methods.append(member)
        return methods
    def get_code_block(self, node):
        # Trả về code text của block (nếu node có position)
        if not hasattr(node, 'position') or not node.position:
            return None
        lines = self.source_code.splitlines()
        start = node.position.line - 1  # vị trí dòng bắt đầu
        # Chỉ cắt được 1 dòng; muốn lấy hết body thì cần end_line, hoặc parse thêm
        return lines[start]  # hoặc slice nhiều dòng nếu xác định được end_line
        
    def _parse_code(self):
        try:
            self.ast_tree = javalang.parse.parse(self.source_code)
        except Exception as e:
            print(f"[ParseError] {e}")
            self.ast_tree = None

    def _parse_file(self):
        if not os.path.exists(self.java_file_path):
            print(f"[ERROR] File not found: {self.java_file_path}")
            return

        try:
            with open(self.java_file_path, 'r', encoding='utf-8', errors='replace') as f:
                self.source_code = f.read()
        except Exception as e:
            print(f"[ERROR] Cannot read file {self.java_file_path}: {e}")
            return

        try:
            self.ast_tree = javalang.parse.parse(self.source_code)
        except javalang.tokenizer.LexerError as e:
            print(f"[LexerError] {self.java_file_path}: {e}")
            self.ast_tree = None
        except javalang.parser.JavaSyntaxError as e:
            print(f"[JavaSyntaxError] {self.java_file_path}: {e}")
            self.ast_tree = None
        except Exception as e:
            print(f"[UnknownError] {self.java_file_path}: {e}")
            self.ast_tree = None

    def print_ast_structure(self):
        """Prints full AST structure (recursively, all fields, all children)"""
        if not self.ast_tree:
            print("[ERROR] AST not parsed!")
            return
        print("\n--- Full AST Structure ---")
        self._print_node(self.ast_tree)

    def _print_node(self, node, indent=0):
        prefix = "    " * indent
        node_type = type(node).__name__
        attrs = []
        # Lấy tất cả trường (slots và attrs) để show
        fields = set(list(getattr(node, 'attrs', [])) + list(getattr(node, '__slots__', [])))
        for attr in fields:
            val = getattr(node, attr, None)
            if isinstance(val, (str, int, float, bool)):
                attrs.append(f"{attr}={repr(val)}")
            elif isinstance(val, (list, tuple, set)) and val and all(isinstance(v, (str, int, float, bool)) for v in val):
                attrs.append(f"{attr}={list(val)}")
        # In node với các attr đơn giản nhất, còn lại đệ quy xuống dưới
        print(f"{prefix}{node_type}{' ('+', '.join(attrs)+')' if attrs else ''}")
        for attr in fields:
            val = getattr(node, attr, None)
            if isinstance(val, javalang.tree.Node):
                self._print_node(val, indent + 1)
            elif isinstance(val, (list, tuple, set)):
                for item in val:
                    if isinstance(item, javalang.tree.Node):
                        self._print_node(item, indent + 1)

    def get_classes_methods(self):
        """Return lists of class and method/constructor nodes."""
        classes, methods = [], []
        if self.ast_tree:
            for _, node in self.ast_tree.filter((javalang.tree.ClassDeclaration, javalang.tree.MethodDeclaration, javalang.tree.ConstructorDeclaration)):
                if isinstance(node, javalang.tree.ClassDeclaration):
                    classes.append(node)
                else:
                    methods.append(node)
        return classes, methods

    def get_top_level_blocks(self):
        """Return list of top-level class/interface/enum declarations."""
        blocks = []
        if self.ast_tree and hasattr(self.ast_tree, "types"):
            for type_decl in self.ast_tree.types:
                if isinstance(type_decl, (javalang.tree.ClassDeclaration, javalang.tree.InterfaceDeclaration, javalang.tree.EnumDeclaration)):
                    blocks.append(type_decl)
        return blocks

    def print_top_level_blocks(self):
        """Print summary of top-level blocks and their direct members."""
        blocks = self.get_top_level_blocks()
        if not blocks:
            print("No top-level class/interface/enum found.")
            return
        print("\n--- Top-level Blocks ---")
        for block in blocks:
            print(f"{type(block).__name__} Name: {getattr(block, 'name', 'N/A')}")
            if hasattr(block, "body") and block.body:
                for member in block.body:
                    member_name = getattr(member, 'name', None)
                    print(f"    - {type(member).__name__}{': '+member_name if member_name else ''}")
            else:
                print("    (No members)")

def ast_to_dict_full(node):
    """
    Convert a javalang AST node to full nested dict,
    preserving ALL info (fields, attrs, literals, lists, sets, positions).
    """
    if isinstance(node, javalang.tree.Node):
        d = {
            "type": type(node).__name__,
            "position": {
                "line": getattr(getattr(node, 'position', None), 'line', None),
                "column": getattr(getattr(node, 'position', None), 'column', None)
            }
        }
        # Collect all attribute names: union of .attrs and .__slots__
        fields = set(list(getattr(node, 'attrs', [])) + list(getattr(node, '__slots__', [])))
        for attr in fields:
            val = getattr(node, attr, None)
            if isinstance(val, javalang.tree.Node):
                d[attr] = ast_to_dict_full(val)
            elif isinstance(val, (list, tuple, set)):
                d[attr] = [ast_to_dict_full(v) for v in val]
            else:
                d[attr] = val
        return d
    elif isinstance(node, (list, tuple, set)):
        return [ast_to_dict_full(n) for n in node]
    else:
        return node

# ==== MAIN DEMO ====
if __name__ == "__main__":
    java_file_path = "example.java"         # Thay bằng file Java thực tế của bạn
    output_json = "example_ast_full.json"
    
    parser = JavaASTParser(java_file_path)
    print_ast_structure = parser.print_ast_structure()
    if parser.ast_tree is None:
        print("[FAIL] Cannot parse AST.")
    else:
        # Chuyển AST thành dict "full" rồi lưu file JSON
        ast_full = ast_to_dict_full(parser.ast_tree)
        with open(output_json, "w", encoding="utf-8") as f:
            json.dump(ast_full, f, ensure_ascii=False, indent=2)
        print(f"[OK] Full AST of {java_file_path} saved to {output_json}.")
        # In 3000 ký tự đầu của AST cho dễ kiểm tra (tránh spam màn hình)
        # print(json.dumps(ast_full, ensure_ascii=False, indent=2)[:3000])
