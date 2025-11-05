# FIRST sets for the expression grammar

grammar = {
    "E":  [["T", "E'"]],
    "E'": [["+", "T", "E'"], ["ε"]],
    "T":  [["F", "T'"]],
    "T'": [["*", "F", "T'"], ["ε"]],
    "F":  [["(", "E", ")"], ["id"]],
}

NT = set(grammar)
SYMS = {s for A in grammar for rhs in grammar[A] for s in rhs}
TERMS = (SYMS - NT) | {"$"}

FIRST = {A:set() for A in NT}
FIRST.update({t:{t} for t in TERMS})
FIRST["ε"] = {"ε"}

def first_seq(seq):
    if not seq: return {"ε"}
    out, all_eps = set(), True
    for X in seq:
        out |= (FIRST[X] - {"ε"})
        if "ε" not in FIRST[X]: all_eps = False; break
    if all_eps: out.add("ε")
    return out

# fixpoint
changed = True
while changed:
    changed = False
    for A in NT:
        for rhs in grammar[A]:
            f = first_seq(rhs)
            if not f <= FIRST[A]:
                FIRST[A] |= f; changed = True

print("Grammar:")
for A, ps in grammar.items():
    print(f"{A} → " + " | ".join(" ".join(p) for p in ps))

print("\nFIRST sets:")
for A in ["E","E'","T","T'","F"]:
    print(f"FIRST({A}) = {sorted(FIRST[A])}")
