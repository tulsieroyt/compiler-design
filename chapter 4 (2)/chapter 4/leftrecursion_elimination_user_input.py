# Left-Recursion Elimination (reads grammar from stdin)
# Input format (n lines):  A -> α1 | α2 | ...
from collections import OrderedDict

def read_grammar():
    n = int(input().strip())
    G = OrderedDict()
    for _ in range(n):
        L = input().strip()
        if not L: continue
        A, rhs = map(str.strip, L.split("->"))
        G[A] = [p.strip() for p in rhs.split("|")]
    return G

def eliminate_left_recursion(G):
    NT = list(G.keys())
    H = OrderedDict((A, G[A][:]) for A in NT)  # copy lists

    for i, Ai in enumerate(NT):
        # remove indirect LR via earlier Aj
        for j in range(i):
            Aj = NT[j]
            newP = []
            for prod in H[Ai]:
                tok = prod.split()
                if tok and tok[0] == Aj:
                    tail = " ".join(tok[1:])
                    for d in H[Aj]:
                        newP.append((d + " " + tail).strip())
                else:
                    newP.append(prod)
            H[Ai] = newP

        # eliminate immediate LR Ai -> Ai α | β
        alpha, beta = [], []
        for prod in H[Ai]:
            tok = prod.split()
            (alpha if tok and tok[0] == Ai else beta).append(" ".join(tok[1:]) if tok and tok[0]==Ai else prod)

        if alpha:
            Aip = Ai + "'"
            while Aip in H: Aip += "'"
            H[Ai] = [((b + " " + Aip).strip() if b else Aip) for b in beta] or [Aip]
            H[Aip] = [((a + " " + Aip).strip() if a else Aip) for a in alpha] + ["ε"]
    return H

if __name__ == "__main__":
    G = read_grammar()
    H = eliminate_left_recursion(G)
    print("Grammar after eliminating left recursion:")
    for A, prods in H.items():
        print(f"{A} -> " + " | ".join(prods))
