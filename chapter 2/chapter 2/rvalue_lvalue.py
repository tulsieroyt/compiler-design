# rvalue_lvalue.py
# Tiny code generator: lvalue/rvalue, three-address code

# ------- Core AST nodes -------
class Id:
    def __init__(self, name):
        self.name = name

class Constant:
    def __init__(self, value):
        self.value = value

class Op:
    def __init__(self, op, y, z):
        self.op, self.y, self.z = op, y, z

class Rel:
    def __init__(self, op, y, z):
        self.op, self.y, self.z = op, y, z

class Access:
    def __init__(self, y, z):            # y[z]
        self.y, self.z = y, z

class Assign:
    def __init__(self, y, z):            # y = z
        self.y, self.z = y, z

class Temporary:
    _n = 0
    @classmethod
    def new(cls):
        cls._n += 1
        return f"t{cls._n}"

# ------- Code emission -------
code = []  # emitted strings

def emit(s: str):
    code.append(s)

# ------- lvalue / rvalue as in the book -------
def lvalue(x):
    # if (x is Id) return x;
    # else if (x is Access(y,z) and y is Id) return Access(y, rvalue(z));
    if isinstance(x, Id):
        return x
    elif isinstance(x, Access) and isinstance(x.y, Id):
        return Access(x.y, rvalue(x.z))
    else:
        raise ValueError("lvalue error")

def rvalue(x):
    # if x is Id or Constant: return x
    if isinstance(x, (Id, Constant)):
        return x

    # if x is Op/Rel: t=new temp; emit "t = rvalue(y) op rvalue(z)"; return t
    if isinstance(x, (Op, Rel)):
        t = Temporary.new()
        y = rvalue(x.y)
        z = rvalue(x.z)
        emit(f"{t} = {as_str(y)} {x.op} {as_str(z)}")
        return Id(t)

    # if x is Access(y,z): t=new temp; emit "t = y[z']"; return t
    if isinstance(x, Access):
        t = Temporary.new()
        zprime = rvalue(x.z)
        emit(f"{t} = {as_str(x.y)}[{as_str(zprime)}]")
        return Id(t)

    # if x is Assign(y,z): z' = rvalue(z); emit "lvalue(y) = z'"; return z'
    if isinstance(x, Assign):
        zprime = rvalue(x.z)
        ylv = lvalue(x.y)
        emit(f"{as_str(ylv)} = {as_str(zprime)}")
        return zprime

    raise ValueError("rvalue: unhandled node")

def as_str(node):
    if isinstance(node, Id):
        return node.name
    if isinstance(node, Constant):
        return str(node.value)
    if isinstance(node, Access):
        return f"{as_str(node.y)}[{as_str(node.z)}]"
    return str(node)

# ------- Small demos (no input needed) -------
def reset():
    code.clear()
    Temporary._n = 0

def demo_1():
    # x = a + b * 3
    reset()
    ast = Assign(
        Id("x"),
        Op("+", Id("a"), Op("*", Id("b"), Constant(3)))
    )
    rvalue(ast)
    print("Demo 1: x = a + b * 3")
    print("\n".join(code), "\n")

def demo_2():
    # x = (a + b) < (c - 1)
    reset()
    ast = Assign(
        Id("x"),
        Rel("<", Op("+", Id("a"), Id("b")), Op("-", Id("c"), Constant(1)))
    )
    rvalue(ast)
    print("Demo 2: x = (a + b) < (c - 1)")
    print("\n".join(code), "\n")

def demo_3():
    # a[i] = b + 2
    reset()
    ast = Assign(
        Access(Id("a"), Id("i")),
        Op("+", Id("b"), Constant(2))
    )
    rvalue(ast)
    print("Demo 3: a[i] = b + 2")
    print("\n".join(code), "\n")

def demo_4():
    # x = a[i + 1] * c
    reset()
    ast = Assign(
        Id("x"),
        Op("*", Access(Id("a"), Op("+", Id("i"), Constant(1))), Id("c"))
    )
    rvalue(ast)
    print("Demo 4: x = a[i + 1] * c")
    print("\n".join(code), "\n")

if __name__ == "__main__":
    demo_1()
    demo_2()
    demo_3()
    demo_4()
