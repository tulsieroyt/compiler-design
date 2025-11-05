import re

# ---- tokenize ----
def tok(s): return re.findall(r"[A-Za-z_]\w*|\d+|[()+\-*/]", s)

# ---- infix -> postfix (shunting-yard) ----
def pf(ts):
    P={"+":1,"-":1,"*":2,"/":2}; out=[]; st=[]
    for t in ts:
        if t[0].isalpha() or t.isdigit(): out.append(t)
        elif t in P:
            while st and st[-1] in P and P[st[-1]]>=P[t]: out.append(st.pop())
            st.append(t)
        elif t=="(": st.append(t)
        elif t==")":
            while st and st[-1]!="(": out.append(st.pop())
            if not st: raise SyntaxError("mismatched )")
            st.pop()
        else: raise SyntaxError(f"bad token {t}")
    while st:
        if st[-1]=="(": raise SyntaxError("mismatched (")
        out.append(st.pop())
    return out

# ---- DAG (value numbering) ----
def dag(post):
    N=[]; K={}
    def intern(k):
        if k in K: return K[k]
        K[k]=len(N); N.append(k); return K[k]
    st=[]
    for t in post:
        if t.isdigit(): st.append(intern(("num",t)))
        elif t[0].isalpha(): st.append(intern(("id",t)))
        else:
            b=st.pop(); a=st.pop(); st.append(intern((t,a,b)))
    if len(st)!=1: raise SyntaxError("bad expr")
    return N, st[0]

# ---- TAC (postorder with memo) ----
def tac(N, root):
    memo={}; code=[]; i=[0]
    def name(v):
        if v in memo: return memo[v]
        op=*N[v],
        if op[0] in ("id","num"): return op[1]
        a=name(op[1]); b=name(op[2]); i[0]+=1; t=f"t{i[0]}"
        code.append(f"{t} = {a} {op[0]} {b}"); memo[v]=t; return t
    res=name(root); return code, res

# ---- pretty DAG ----
def dump(N):
    print("DAG (value numbers):")
    for i,k in enumerate(N):
        if k[0] in ("id","num"): print(f"[{i}] {k[0]}:{k[1]}")
        else: print(f"[{i}] {k[0]} ({k[1]}, {k[2]})")

if __name__=="__main__":
    s=input("expr (Enter for a + a*(b-c) + (b-c)*d): ").strip() or "a + a*(b - c) + (b - c)*d"
    N,r = dag(pf(tok(s)))
    dump(N)
    code,res = tac(N,r)
    print("\nThree-address code:")
    for line in code: print(line)
    print("result =", res)
