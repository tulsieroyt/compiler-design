import sys

class Parser:
    def __init__(self):
        self.lookahead = self._read()

    def _read(self):
        ch = sys.stdin.read(1)
        return ch if ch != "" else None

    def match(self, t):
        if self.lookahead == t:
            self.lookahead = self._read()
        else:
            raise SyntaxError("syntax error")

    def term(self):
        # if (isDigit(lookahead)) { print(lookahead); match(lookahead); }
        if self.lookahead is not None and self.lookahead.isdigit():
            sys.stdout.write(self.lookahead)
            self.match(self.lookahead)
        else:
            raise SyntaxError("syntax error")

    def expr(self):
        # term(); while (lookahead == '+' or '-') { match; term; print op; }
        self.term()
        while True:
            if self.lookahead == '+':
                self.match('+'); self.term(); sys.stdout.write('+')
            elif self.lookahead == '-':
                self.match('-'); self.term(); sys.stdout.write('-')
            else:
                return

if __name__ == "__main__":
    # Usage example: echo "9+5-2" | python3 this_file.py
    p = Parser()
    p.expr()
    sys.stdout.write("\n")
