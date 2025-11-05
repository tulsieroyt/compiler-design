import io

# ----- Your lexer code (unchanged) -----
class Tag:
    TRUE  = "TRUE"
    FALSE = "FALSE"
    ID    = "ID"
    NUM   = "NUM"
    EOF   = "EOF"

class Token:
    def __init__(self, tag, lexeme=None): self.tag, self.lexeme = tag, lexeme
    def __repr__(self): return f"<{self.tag}:{self.lexeme or ''}>"

class Word(Token):
    def __init__(self, tag, lexeme): super().__init__(tag, lexeme)

class Num(Token):
    def __init__(self, value): super().__init__(Tag.NUM, value)

class Lexer:
    def __init__(self, stream):
        self.stream = stream
        self.line   = 1
        self.peek   = ' '
        self.words  = {}
        self.reserve(Word(Tag.TRUE,  "true"))
        self.reserve(Word(Tag.FALSE, "false"))

    def reserve(self, w: Word):
        self.words[w.lexeme] = w

    def _read(self):
        ch = self.stream.read(1)
        return ch if ch != "" else None

    def scan(self):
        # skip whitespace and count lines
        while True:
            self.peek = self._read()
            if self.peek is None:
                return Token(Tag.EOF)
            if self.peek == ' ' or self.peek == '\t':
                continue
            elif self.peek == '\n':
                self.line += 1
            else:
                break

        # number
        if self.peek.isdigit():
            v = 0
            while self.peek is not None and self.peek.isdigit():
                v = 10*v + int(self.peek)
                self.peek = self._read()
            return Num(v)

        # identifier / keyword
        if self.peek.isalpha():
            b = []
            while self.peek is not None and (self.peek.isalpha() or self.peek.isdigit()):
                b.append(self.peek)
                self.peek = self._read()
            s = "".join(b)
            w = self.words.get(s)
            if w is not None:
                return w
            w = Word(Tag.ID, s)
            self.words[s] = w
            return w

        # any single-char token
        t = Token(self.peek, self.peek)
        self.peek = ' '
        return t
# ----- End of your lexer code -----

# ----- Demo: no user input, just fixed examples -----
def run_demo():
    # You can change this sample source to see different tokens
    source = """true false
x1 123 ; ( ) + - *
y99
"""

    lex = Lexer(io.StringIO(source))
    print("SOURCE:")
    print(source)
    print("TOKENS (tag:lexeme) — line number shown when a newline was crossed:")

    current_line = lex.line
    while True:
        tok = lex.scan()
        if lex.line != current_line:
            current_line = lex.line
            print(f"-- line {current_line} --")
        if tok.tag == Tag.EOF:
            print("<EOF:>")
            break
        # easy-to-read print
        print(f"{tok.tag}:{tok.lexeme}")

if __name__ == "__main__":
    run_demo()
