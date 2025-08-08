import javalang.tree
from collections import defaultdict

class CallGraphBuilderJava:
    """
    Build call graph (caller → set of callees) from Java AST.
    Support forward/backward slicing for vulnerability detection.
    """

    def __init__(self):
        self.call_graph = defaultdict(set)    # method_name -> set(method_name)
        self.reverse_graph = defaultdict(set) # callee -> set(caller)

    def build_call_graph(self, ast_tree):
        """
        Build call graph: method_name → set of called method names
        """
        if not ast_tree:
            return
        for path, node in ast_tree.filter(javalang.tree.MethodDeclaration):
            method_name = node.name
            for _, child in node.filter(javalang.tree.MethodInvocation):
                invoked = child.member
                if invoked:  # bỏ qua None
                    self.call_graph[method_name].add(invoked)
                    self.reverse_graph[invoked].add(method_name)

    def forward_slice(self, entry_methods):
        """
        Trả về tất cả methods reachable từ entry_methods (qua call graph).
        """
        visited = set()
        stack = list(entry_methods)
        while stack:
            current = stack.pop()
            if current not in visited:
                visited.add(current)
                stack.extend(self.call_graph.get(current, []))
        return visited

    def backward_slice(self, target_methods):
        """
        Trả về tất cả methods mà từ đó gọi tới target_methods.
        """
        visited = set()
        stack = list(target_methods)
        while stack:
            current = stack.pop()
            if current not in visited:
                visited.add(current)
                stack.extend(self.reverse_graph.get(current, []))
        return visited

    def print_call_graph(self):
        print("\n--- Call Graph ---")
        for method, callees in self.call_graph.items():
            print(f"  {method} calls: {', '.join(sorted(callees))}")

    def get_all_methods(self):
        """Trả về set tên tất cả methods xuất hiện trong graph."""
        return set(self.call_graph.keys()) | set(self.reverse_graph.keys())

# --- Example usage ---
if __name__ == "__main__":
    from JavaASTParser import JavaASTParser

    parser = JavaASTParser("Example.java")
    graph_builder = CallGraphBuilderJava()
    graph_builder.build_call_graph(parser.ast_tree)
    graph_builder.print_call_graph()

    entry_methods = ['main']
    forward_methods = graph_builder.forward_slice(entry_methods)
    print("\nForward slice from 'main':", forward_methods)

    target_methods = ['executeQuery']
    backward_methods = graph_builder.backward_slice(target_methods)
    print("Backward slice to 'executeQuery':", backward_methods)
