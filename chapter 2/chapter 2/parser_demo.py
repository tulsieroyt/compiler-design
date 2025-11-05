# --- Tokens ---
TOK_EXPR   = "expr"
TOK_IF     = "if"
TOK_FOR    = "for"
TOK_OTHER  = "other"
TOK_LPAREN = "("
TOK_RPAREN = ")"
TOK_SEMI   = ";"

class Input:
    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0
    @property
    def lookahead(self):
        return self.tokens[self.i] if self.i < len(self.tokens) else None
    def next_token(self):
        self.i += 1

inp = None  # global-like holder set in __main__

def report(msg):
    raise SyntaxError(msg)

def match(t):
    if inp.lookahead == t:
        inp.next_token()
    else:
        report("syntax error")

def optexpr():
    if inp.lookahead == TOK_EXPR:
        match(TOK_EXPR)

def stmt():
    la = inp.lookahead
    if la == TOK_EXPR:
        match(TOK_EXPR); match(TOK_SEMI)
    elif la == TOK_IF:
        match(TOK_IF); match(TOK_LPAREN); match(TOK_EXPR); match(TOK_RPAREN); stmt()
    elif la == TOK_FOR:
        match(TOK_FOR); match(TOK_LPAREN)
        optexpr(); match(TOK_SEMI); optexpr(); match(TOK_SEMI); optexpr()
        match(TOK_RPAREN); stmt()
    elif la == TOK_OTHER:
        match(TOK_OTHER)
    else:
        report("syntax error")

# --- tiny tokenizer for our toy grammar ---
def tokenize(s: str):
    out = []
    i = 0
    words = {TOK_EXPR, TOK_IF, TOK_FOR, TOK_OTHER}
    while i < len(s):
        ch = s[i]
        if ch.isspace():
            i += 1; continue
        if ch in "();":
            out.append(ch); i += 1; continue
        j = i
        while j < len(s) and (not s[j].isspace()) and s[j] not in "();":
            j += 1
        w = s[i:j]
        if w not in words:
            raise ValueError(f"Unknown token: {w!r} (use expr/if/for/other)")
        out.append(w)
        i = j
    return out

if __name__ == "__main__":
    import sys
    line = " ".join(sys.argv[1:]) or sys.stdin.readline()
    tokens = tokenize(line)
    print("TOKENS:", tokens)
    inp = Input(tokens)   # set holder (no 'global' needed)
    try:
        stmt()
        if inp.lookahead is not None:
            raise SyntaxError("syntax error")
        print("RESULT: OK")
    except SyntaxError as e:
        print("RESULT:", e)
