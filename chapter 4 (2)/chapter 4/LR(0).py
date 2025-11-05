# LR(0) automaton for the augmented expression grammar

G = {
    "E'":[["E"]],
    "E" : [["E","+","T"],["T"]],
    "T" : [["T","*","F"],["F"]],
    "F" : [["(","E",")"],["id"]],
}
NT = set(G)
SYM = set(s for A in G for rhs in G[A] for s in rhs)

def closure(I):
    I=set(I); ch=True
    while ch:
        ch=False
        for A,r,d in list(I):
            if d<len(r) and r[d] in NT:
                B=r[d]
                for p in G[B]:
                    it=(B,tuple(p),0)
                    if it not in I: I.add(it); ch=True
    return frozenset(I)

def goto(I,X):
    J={(A,r,d+1) for (A,r,d) in I if d<len(r) and r[d]==X}
    return closure(J) if J else frozenset()

def canon():
    C=[closure({("E'",("E",),0)})]; trans={}
    i=0
    while i<len(C):
        for X in SYM:
            J=goto(C[i],X)
            if J:
                if J not in C: C.append(J)
                trans[(i,X)] = C.index(J)
        i+=1
    return C,trans

def show(C,trans):
    def fmt(it):
        A,r,d=it; l=' '.join(r[:d]); rr=' '.join(r[d:])
        return f"{A}→{l}·{rr}".replace('  ',' ')
    for i,I in enumerate(C):
        acc = any(A=="E'" and d==1 for (A,r,d) in I)
        print(f"I{i}: "+"{ "+", ".join(fmt(x) for x in sorted(I))+" }"+("  [accept]" if acc else ""))
        outs=sorted((X,j) for (k,X),j in trans.items() if k==i)
        if outs: print("   " + ", ".join(f"--{X}--> I{j}" for X,j in outs))

if __name__=="__main__":
    C,trans=canon(); show(C,trans)
