import javalang
from VulnerabilityDictionary import VulnerabilityDictionaryJava

class ASTMarkerJava:
    """
    Traverse Java AST and mark nodes that are potentially related to security vulnerabilities
    based on a provided vulnerability dictionary.
    """

    def __init__(self, vuln_dict: VulnerabilityDictionaryJava, source_lines=None):
        self.vuln_dict = vuln_dict
        self.marked_nodes = [] # [(node, vuln_type, description)]
        self.source_lines = source_lines if source_lines else []

    def _short_val(self, node):
        if isinstance(node, javalang.tree.Node):
            if hasattr(node, 'name') and getattr(node, 'name', None):
                return f"{type(node).__name__}(name={node.name})"
            if hasattr(node, 'value') and getattr(node, 'value', None):
                return f"{type(node).__name__}(value={repr(node.value)})"
            return type(node).__name__
        if node is None:
            return "None"
        return repr(node)

    def _mark_node(self, node, vuln_type, description):
        if not hasattr(node, '_vulnerability_marks'):
            node._vulnerability_marks = []
        mark_info = {"type": vuln_type, "description": description}
        node._vulnerability_marks.append(mark_info)
        self.marked_nodes.append((node, vuln_type, description))

    def _traverse_and_mark(self, node):
        if not isinstance(node, javalang.tree.Node):
            return

        # --- Marking rules ---
        for vuln_type, keywords in self.vuln_dict.vuln_keywords.items():
            for keyword in keywords:
                # 1. MethodInvocation: function/API call
                if isinstance(node, javalang.tree.MethodInvocation):
                    # (a) Match member directly
                    if keyword.startswith("*.") and isinstance(node, javalang.tree.MethodInvocation):
                        # Ví dụ: '*.parse' sẽ match tất cả X.parse
                        if node.member == keyword[2:]:
                            self._mark_node(node, vuln_type, f"Sensitive API call (wildcard): {node.member} (keyword: {keyword})")
                            continue
                    if keyword == node.member:
                        self._mark_node(node, vuln_type, f"Sensitive API call: {node.member} (keyword: {keyword})")
                        continue

                    # (b) qualifier.member (qualifier can be MemberReference, ReferenceType, str)
                    qualifier = getattr(node, 'qualifier', None)
                    qualified_name = None
                    if isinstance(qualifier, javalang.tree.MemberReference):
                        qualified_name = f"{qualifier.member}.{node.member}"
                    elif isinstance(qualifier, javalang.tree.ReferenceType):
                        qualified_name = f"{qualifier.name}.{node.member}"
                    elif isinstance(qualifier, str):
                        qualified_name = f"{qualifier}.{node.member}"
                    if qualified_name and qualified_name == keyword:
                        self._mark_node(node, vuln_type, f"Sensitive API call: {qualified_name} (keyword: {keyword})")
                        continue

                    # (c) Special for String.format/concat/append
                    if node.member in ["format", "concat", "append"]:
                        if isinstance(qualifier, javalang.tree.MemberReference) and qualifier.member in ["String", "StringBuilder", "StringBuffer"]:
                            if keyword == f"{qualifier.member}.{node.member}":
                                self._mark_node(node, vuln_type, f"Dynamic string operation: {qualifier.member}.{node.member} (keyword: {keyword})")
                                continue

                # 2. ClassCreator: object instantiation
                elif isinstance(node, javalang.tree.ClassCreator):
                    class_name = getattr(node.type, 'name', '')
                    if class_name == keyword:
                        self._mark_node(node, vuln_type, f"Sensitive object creation: {class_name} (keyword: {keyword})")
                        continue
                    # Special case for new File with dynamic input (CWE-22)
                    if class_name == 'File' and keyword == 'new File':
                        if node.arguments and not isinstance(node.arguments[0], javalang.tree.Literal):
                            self._mark_node(node, vuln_type, "File created from dynamic input, potential path traversal.")
                            continue

                # 3. Literal: constant value
                elif isinstance(node, javalang.tree.Literal) and isinstance(node.value, str):
                    # Path traversal pattern
                    if keyword == '..' and '..' in node.value:
                        self._mark_node(node, vuln_type, "Literal contains '..' (dot-dot), potential directory traversal.")
                        continue
                    # XSS, SQLi, ...: any sensitive pattern in string literal
                    if keyword in node.value:
                        self._mark_node(node, vuln_type, f"Literal contains sensitive keyword: '{keyword}' (in '{node.value}')")
                        continue

                # 4. BinaryOperation: string concat (+)
                elif isinstance(node, javalang.tree.BinaryOperation) and node.operator == '+':
                    if keyword == '+':
                        # Sửa ở đây từ operandl/operandr thành left/right
                        if (isinstance(node.left, javalang.tree.Literal) and isinstance(node.left.value, str)) or \
                        (isinstance(node.right, javalang.tree.Literal) and isinstance(node.right.value, str)):
                            self._mark_node(node, vuln_type, "String concatenation (+) detected, potential dynamic query/command.")
                            continue


                # 5. Annotations: for security-related CWEs
                elif hasattr(node, 'annotations') and node.annotations:
                    for annotation in node.annotations:
                        if hasattr(annotation, 'name') and annotation.name == keyword:
                            self._mark_node(node, vuln_type, f"Security annotation: @{keyword}")
                            continue

        # --- Recursively mark all children ---
        for attr_name in getattr(node, 'attrs', []):
            attr_value = getattr(node, attr_name)
            if attr_value is None:
                continue
            if isinstance(attr_value, javalang.tree.Node):
                self._traverse_and_mark(attr_value)
            elif isinstance(attr_value, (list, tuple)):
                for item in attr_value:
                    if isinstance(item, javalang.tree.Node):
                        self._traverse_and_mark(item)
    def get_marked_keywords(self):
        """Return list of all API/keyword that were marked (unique, lowercased)."""
        keys = set()
        for node, vuln_type, description in self.marked_nodes:
            if hasattr(node, 'member'):
                keys.add(str(node.member).lower())
            elif hasattr(node, 'name'):
                keys.add(str(node.name).lower())
            elif hasattr(node, 'value'):
                keys.add(str(node.value).lower())
        return list(keys)

    def mark_vulnerable_nodes_in_block(self, ast_block):
        """Marks vulnerable nodes in a specific AST block (class, method, ...)."""
        if not isinstance(ast_block, javalang.tree.Node):
            print(f"Error: ast_block must be a javalang.tree.Node. Got: {type(ast_block)}")
            return
        self.marked_nodes = [] # reset for each block
        self._traverse_and_mark(ast_block)

    def get_marked_nodes(self):
        """Return list of (node, vuln_type, description)."""
        return self.marked_nodes

    def print_marked_nodes(self):
        if not self.marked_nodes:
            print("No marked nodes found.")
            return
        print("\n--- Marked Vulnerable Nodes ---")
        for node, vuln_type, description in self.marked_nodes:
            node_type = type(node).__name__
            node_name = getattr(node, 'name', getattr(node, 'member', getattr(node, 'value', 'N/A')))
            position = getattr(node, 'position', None)
            line_info = f" (Line: {position.line}, Col: {position.column})" if position else ""
            print(f"  Vulnerability Type: {vuln_type}")
            print(f"    Node: {node_type} - {node_name}{line_info}")
            print(f"    Description: {description}")
            if hasattr(node, '_vulnerability_marks'):
                for mark in node._vulnerability_marks:
                    print(f"      Internal Mark: {mark['type']} - {mark['description']}")
            print("-" * 30)

# ---- Example usage ----
if __name__ == "__main__":
    from JavaASTParser import JavaASTParser
    # File Java bất kỳ
    java_file_path = "Temp.java"
    parser = JavaASTParser(java_file_path)
    if parser.ast_tree is None:
        print("AST parse failed, cannot mark.")
    else:
        vuln_dict = VulnerabilityDictionaryJava()
        for block in parser.get_top_level_blocks():
            marker = ASTMarkerJava(vuln_dict, source_lines=parser.source_code.splitlines())
            marker.mark_vulnerable_nodes_in_block(block)
            marker.print_marked_nodes()
