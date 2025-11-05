# LL(1) table for the expression grammar

# --- Grammar (ε is empty) ---
G = {
    "E" : [["T","E'"]],
    "E'": [["+", "T", "E'"], ["ε"]],
    "T" : [["F","T'"]],
    "T'": [["*", "F", "T'"], ["ε"]],
    "F" : [["(", "E", ")"], ["id"]],
}
START = "E"

# --- Symbols ---
NT = set(G)
T  = set(s for A in G for rhs in G[A] for s in rhs if s not in NT and s!="ε")
T.add("$")

# --- FIRST ---
FIRST = {A:set() for A in NT}; FIRST.update({t:{t} for t in T}); FIRST["ε"]={"ε"}
def first_seq(seq):
    if not seq: return {"ε"}
    out, all_eps = set(), True
    for X in seq:
        out |= (FIRST[X]-{"ε"})
        if "ε" not in FIRST[X]: all_eps=False; break
    if all_eps: out.add("ε")
    return out

changed=True
while changed:
    changed=False
    for A in NT:
        for rhs in G[A]:
            f = first_seq(rhs)
            if not f <= FIRST[A]:
                FIRST[A] |= f; changed=True

# --- FOLLOW ---
FOLLOW = {A:set() for A in NT}; FOLLOW[START].add("$")
changed=True
while changed:
    changed=False
    for A in NT:
        for rhs in G[A]:
            for i,X in enumerate(rhs):
                if X in NT:
                    beta = rhs[i+1:]
                    fb = first_seq(beta)
                    add = fb-{"ε"}
                    if not add <= FOLLOW[X]:
                        FOLLOW[X] |= add; changed=True
                    if "ε" in fb or not beta:
                        if not FOLLOW[A] <= FOLLOW[X]:
                            FOLLOW[X] |= FOLLOW[A]; changed=True

# --- Table M[A,a] ---
orderT = [t for t in ["id","+","*","(",")","$"] if t in T]
M = {A:{t:"" for t in orderT} for A in NT}
def pstr(A,rhs): return f"{A} → {' '.join(rhs) if rhs!=['ε'] else 'ε'}"

for A in NT:
    for rhs in G[A]:
        fa = first_seq(rhs)
        for a in (fa-{"ε"}):
            M[A][a] = pstr(A,rhs) if not M[A][a] else M[A][a]+" | "+pstr(A,rhs)
        if "ε" in fa:
            for b in FOLLOW[A]:
                M[A][b] = pstr(A,rhs) if not M[A][b] else M[A][b]+" | "+pstr(A,rhs)

# --- Pretty print ---
hdr = ["NONTERM"]+orderT
rows = [[A]+[M[A][t] or "—" for t in orderT] for A in ["E","E'","T","T'","F"]]
w = [max(len(x) for x in col) for col in zip(hdr,*rows)]
fmt = " | ".join(f"{{:<{k}}}" for k in w)
print("FIRST:");   [print(f"{A}: {sorted(FIRST[A])}") for A in ["E","E'","T","T'","F"]]
print("\nFOLLOW:"); [print(f"{A}: {sorted(FOLLOW[A])}") for A in ["E","E'","T","T'","F"]]
print("\nPredictive Parsing Table M[A,a]:")
print(fmt.format(*hdr)); print("-+-".join("-"*k for k in w))
for r in rows: print(fmt.format(*r))
