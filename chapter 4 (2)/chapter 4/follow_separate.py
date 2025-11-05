# FOLLOW sets (expression grammar)

G = {
    "E":[["T","E'"]], "E'":[["+","T","E'"],["ε"]],
    "T":[["F","T'"]], "T'":[["*","F","T'"],["ε"]],
    "F":[["(","E",")"],["id"]],
}
NT=set(G); SYM={s for A in G for r in G[A] for s in r}; T=(SYM-NT)|{"$"}

# FIRST (minimal, internal)
FIRST={x:({x} if x in T else set()) for x in NT|T}; FIRST["ε"]={"ε"}
def first_seq(seq):
    out,set_eps=set(),True
    for X in seq:
        out|=FIRST[X]-{"ε"}
        if "ε" not in FIRST[X]: set_eps=False; break
    if set_eps: out.add("ε")
    return out
chg=True
while chg:
    chg=False
    for A in NT:
        for r in G[A]:
            s=first_seq(r)
            if not s<=FIRST[A]: FIRST[A]|=s; chg=True

# FOLLOW
FOLLOW={A:set() for A in NT}; FOLLOW["E"].add("$")
chg=True
while chg:
    chg=False
    for A in NT:
        for r in G[A]:
            for i,X in enumerate(r):
                if X in NT:
                    beta=r[i+1:]; fb=first_seq(beta)
                    add=(fb-{"ε"}) | (FOLLOW[A] if ("ε" in fb or not beta) else set())
                    if not add<=FOLLOW[X]: FOLLOW[X]|=add; chg=True

print("FOLLOW sets:")
for A in ["E","E'","T","T'","F"]:
    print(f"FOLLOW({A}) = {sorted(FOLLOW[A])}")
