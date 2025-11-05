# Bottom-up (shift–reduce) parser for expressions: id, +, *, (, ), $
# Language matches the given grammar (factor/prime form), using operator precedence.

TERMS = ["id","+","*","(",")","$"]

# precedence relations a • b  -> '<' (shift), '>' (reduce), '=' (match), None(error)
REL = {t:{u:None for u in TERMS} for t in TERMS}
def setr(a,b,v): REL[a][b]=v
# $ with start
setr("$","id","<"); setr("$","(","<")
# id relations
for b in ["+","*",")","$"]: setr("id",b,">")
# '+' relations
for b in ["id","("]: setr("+",b,"<")
for b in ["+",")","$"]: setr("+",b,">")
setr("+","*","<")
# '*' relations
for b in ["id","("]: setr("*",b,"<")
for b in ["+","*",")","$"]: setr("*",b,">")
# '(' relations
for b in ["id","+","*","("]: setr("(",b,"<")
setr("(",")","=")
# ')' relations
for b in ["+","*",")","$"]: setr(")",b,">")

def lex(s):
    out=[]; i=0
    isid=lambda c:c.isalnum() or c=="_"
    while i<len(s):
        c=s[i]
        if c.isspace(): i+=1
        elif c in "+*()": out.append(c); i+=1
        elif c.isalpha() or c.isdigit() or c=="_":
            j=i+1
            while j<len(s) and isid(s[j]): j+=1
            out.append("id"); i=j
        else: raise SyntaxError(f"illegal char {c!r} at {i}")
    out.append("$"); return out

def top_term(stack):
    for x in reversed(stack):
        if x in TERMS: return x
    return "$"

def reduce_handle(stack):
    # try known handles (rightmost)
    if stack and stack[-1]=="id": stack[-1]="E"; return "Reduce F->id, T->F T' (ε), E->T E'(ε)"
    if len(stack)>=3 and stack[-3:] == ["(","E",")"]:
        stack[-3:]=["E"]; return "Reduce F->(E), T->F T'(ε), E->T E'(ε)"
    if len(stack)>=3 and stack[-3:]==["E","*","E"]:
        stack[-3:]=["E"]; return "Reduce T'->* F T', E->T E'(ε)"
    if len(stack)>=3 and stack[-3:]==["E","+","E"]:
        stack[-3:]=["E"]; return "Reduce E'->+ T E'"
    return None

def parse(inp):
    tokens=lex(inp)
    stack=["$"]; i=0; step=1
    print(f"{'Step':>4}  {'Stack':<20} {'Input':<20} Action")
    while True:
        a=top_term(stack); b=tokens[i]
        if stack==["$","E"] and b=="$":
            print(f"{step:>4}  {''.join(stack):<20} {'$':<20} ACCEPT"); return
        rel=REL[a][b]
        if rel in ("<","="):             # SHIFT
            stack.append(b); i+=1
            print(f"{step:>4}  {''.join(stack):<20} {' '.join(tokens[i:]):<20} Shift {b}")
        elif rel==">":                    # REDUCE
            act=reduce_handle(stack)
            if not act: raise SyntaxError("no valid handle to reduce")
            print(f"{step:>4}  {''.join(stack):<20} {' '.join(tokens[i:]):<20} {act}")
        else:
            raise SyntaxError(f"precedence error: {a} ? {b}")
        step+=1

if __name__=="__main__":
    tests=["id+id*id","(id+id)*id","a*(b+c*(d+e))","id+*id"]
    for s in tests:
        print("\nINPUT:", s)
        try: parse(s)
        except Exception as e: print("SYNTAX ERROR →", e)
