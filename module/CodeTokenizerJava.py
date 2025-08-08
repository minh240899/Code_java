import re

class CodeTokenizerJava:
    """
    Tokenizes Java source code (remove comments, smart bucket for numbers, map strings).
    """

    # Các số đặc biệt cần giữ lại (0, 1, -1, các port, v.v...)
    SPECIAL_NUMBERS = {
        "0", "1", "-1",
        "20", "21", "22", "23", "25", "53", "80", "110", "119", "123", "137", "143", "161",
        "443", "465", "587", "993", "995", "1433", "1521", "3306", "3389", "5432", "8080"
        # ... bạn bổ sung thêm nếu muốn
    }

    def __init__(self):
        self.token_sequences = []

    @staticmethod
    def remove_comments(code):
        # Xóa // ... và /* ... */
        code = re.sub(r'//.*', '', code)
        code = re.sub(r'/\*.*?\*/', '', code, flags=re.DOTALL)
        return code

    @classmethod
    def map_num_bit(cls, tok):
        if tok in cls.SPECIAL_NUMBERS:
            return tok
        # Integer literal
        if re.fullmatch(r"-?\d+", tok):
            val = abs(int(tok))
            if val < 2**8:
                return "<num_8bit>"
            elif val < 2**16:
                return "<num_16bit>"
            elif val < 2**32:
                return "<num_32bit>"
            else:
                return "<num_large>"
        return tok

    def tokenize(self, java_code):
        code = self.remove_comments(java_code)
        # Regex: tách token
        tokens = re.findall(
            r'\b\w+\b|\"[^\"]*\"|\'[^\']*\'|[\(\)\{\}\[\];,=.+\-/*%<>!&|^~?:]',
            code
        )
        processed = []
        for t in tokens:
            # Chuỗi
            if re.fullmatch(r'"[^"]*"', t) or re.fullmatch(r"'[^']*'", t):
                processed.append("<str>")
            # Unicode escape như u0001
            elif re.fullmatch(r'(\\)?u[0-9a-fA-F]{4}', t):
                processed.append("<unicode_escape>")
            else:
                processed.append(self.map_num_bit(t))
        self.token_sequences.append(processed)
        return processed

    def get_token_sequences(self):
        return self.token_sequences

# ==== Example usage ====
if __name__ == "__main__":
    java_code = '''
    // Đây là comment 1 dòng
    /*
      Đây là comment nhiều dòng
     */
    public class HelloWorld {
        public static void main(String[] args) {
            int port = 8080;
            int a = 12345;
            int b = 80;
            int c = -1;
            int d = 65535;
            int e = 2147483647;
            String msg = "Hello, World!";
            char ch = 'A';
            int uni = u0001;
        }
    }
    '''
    tokenizer = CodeTokenizerJava()
    tokens = tokenizer.tokenize(java_code)
    print("Tokens:", tokens)
