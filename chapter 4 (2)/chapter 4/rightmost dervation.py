# Rightmost derivation (reads grammar)
from collections import defaultdict

# --- read grammar ---
n = int(input().strip())
G, NT = defaultdict(list), set()
for _ in range(n):
    lhs, rhs = map(str.strip, input().split("->"))
    lhs = lhs.strip(); NT.add(lhs)
    for p in rhs.split("|"):
        p = p.replace(" ", "")
        if p: G[lhs].append(p)

target = input("target: ").strip()

def derive(symbols, steps):
    s = "".join(symbols)
    if s == target: return steps + [s]
    if len(s) > len(target): return None
    # prune by terminal suffix match
    suf = []
    for ch in reversed(symbols):
        if ch in NT: break
        suf.append(ch)
    if not target.endswith("".join(reversed(suf))): return None
    # expand rightmost nonterminal
    for i in range(len(symbols)-1, -1, -1):
        X = symbols[i]
        if X in NT:
            for prod in G[X]:
                nxt = symbols[:i] + list(prod) + symbols[i+1:]
                r = derive(nxt, steps + [s])
                if r: return r
            return None
    return None

der = derive(["S"], [])
if der:
    print("Rightmost derivation:")
    for i, st in enumerate(der): print(f"Step {i}: {st}")
else:
    print("No derivation found.")
