# --------- LEXER (tokens: 'id', '+', '*', '(', ')', '$') ----------
def lex(s):
    toks, i, n = [], 0, len(s)
    def isid(c): return c.isalnum() or c == "_"
    while i < n:
        c = s[i]
        if c.isspace(): i += 1; continue
        if c in "+*()": toks.append(c); i += 1; continue
        if c.isalpha() or c.isdigit() or c == "_":
            j = i + 1
            while j < n and isid(s[j]): j += 1
            toks.append("id"); i = j; continue
        raise SyntaxError(f"illegal char {c!r} at {i}")
    toks.append("$")
    return toks

# --------- LEFTMOST-DERIVATION RECORDER ----------
sf = []       # current sentential form (list of symbols)
steps = []    # "Step k: <sentential-form>"

def start_derivation():
    sf[:] = ["E"]
    steps[:] = [f"Step 1: {' '.join(sf)}"]

def apply(nt, rhs):  # replace LEFTMOST nonterminal nt by rhs (list)
    i = next((k for k, s in enumerate(sf) if s in {"E","E'","T","T'","F"}), None)
    if i is None or sf[i] != nt:
        raise RuntimeError(f"internal: tried to expand {nt} but leftmost is {sf[i] if i is not None else None}")
    sf[i:i+1] = rhs            # ε => rhs=[]
    steps.append(f"Step {len(steps)+1}: {' '.join(sf) if sf else 'ε'}")

# --------- RD PARSER (LL(1)) with step-aware errors ----------
class RDError(Exception):
    def __init__(self, msg, step): super().__init__(msg); self.step = step

toks = []; p = 0
def look(): return toks[p]
def eat(k):
    global p
    if look() != k:
        # error occurs in the *next* step after the last derivation shown
        raise RDError(f"expected {k}, got {look()}", step=len(steps)+1)
    p += 1

# E  → T E'
def E():  apply("E", ["T","E'"]); T(); Ep()

# E' → + T E' | ε
def Ep():
    if look() == "+":
        apply("E'", ["+","T","E'"]); eat("+"); T(); Ep()
    elif look() in (")", "$"):
        apply("E'", [])   # ε
    else:
        raise RDError("E' expected '+' or follow (')' or '$')", step=len(steps)+1)

# T  → F T'
def T():  apply("T", ["F","T'"]); F(); Tp()

# T' → * F T' | ε
def Tp():
    if look() == "*":
        apply("T'", ["*","F","T'"]); eat("*"); F(); Tp()
    elif look() in ("+", ")", "$"):
        apply("T'", [])   # ε
    else:
        raise RDError("T' expected '*' or follow ('+',' )',' $')", step=len(steps)+1)

# F  → ( E ) | id
def F():
    if look() == "(":
        apply("F", ["(", "E", ")"]); eat("("); E(); eat(")")
    elif look() == "id":
        apply("F", ["id"]); eat("id")
    else:
        raise RDError("F expected '(' or 'id'", step=len(steps)+1)

def parse_and_derive(s):
    global toks, p
    toks, p = lex(s), 0
    start_derivation()
    E()
    if look() != "$":
        raise RDError("extra input after valid expression", step=len(steps)+1)
    return steps

# ----------------- DEMO -----------------
if __name__ == "__main__":
    tests = ["id+id*id", "(id+id)*id", "a*(b+c*(d+e))", "id+*id"]
    for s in tests:
        print("\nINPUT:", s)
        try:
            out = parse_and_derive(s)
            for line in out: print(line)
            print("Result: ACCEPT")
        except RDError as e:
            # 1) derivation so far
            for line in steps: print(line)
            # 2) where the error happened
            print(f"Error at Step {e.step}")
            # 3) the error message
            print("SYNTAX ERROR →", e)
