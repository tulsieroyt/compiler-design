# --------------------------------------------
# Symbol table with nesting (Demo)
# Based on the algorithm from the compiler book
# --------------------------------------------

class Env:
    """One scope (environment). 'prev' links to the outer scope."""
    def __init__(self, prev=None):
        self.prev = prev
        self.table = {}

    def put(self, name, sym):
        self.table[name] = sym

    def get(self, name):
        e = self
        while e is not None:
            if name in e.table:
                return e.table[name]
            e = e.prev
        return None

class Symbol:
    def __init__(self, name, typ):
        self.name = name
        self.type = typ

# Fake tokens to mirror the book
class TypeTok:
    def __init__(self, lexeme):
        self.lexeme = lexeme
    def __repr__(self): return f"TypeTok({self.lexeme!r})"

class IdTok:
    def __init__(self, lexeme):
        self.lexeme = lexeme
    def __repr__(self): return f"IdTok({self.lexeme!r})"

def print_act(s):  
    # Mirrors the book's print action
    print(s, end="")

class DemoParser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0
        self.top = None  # current top Env

    def la(self):
        return self.tokens[self.i] if self.i < len(self.tokens) else None

    def eat(self):
        self.i += 1

    def program(self):
        # { top = null; } block
        self.top = None
        self.block()

    def block(self):
        # '{'  { saved = top; top = new Env(top); print("{ "); }
        assert self.la() == "{"
        self.eat()
        saved = self.top
        self.top = Env(self.top)
        print_act("{ ")

        self.decls()
        self.stmts()

        # '}'  { top = saved; print("} "); }
        assert self.la() == "}"
        self.eat()
        self.top = saved
        print_act("} ")

    def decls(self):
        # decls -> decls decl | ε
        while isinstance(self.la(), TypeTok):
            self.decl()

    def decl(self):
        # type id ';' { s = new Symbol; top.put(id.lexeme,s); }
        typ = self.la(); self.eat()
        ident = self.la(); self.eat()
        assert self.la() == ";"; self.eat()
        s = Symbol(ident.lexeme, typ.lexeme)
        self.top.put(ident.lexeme, s)

    def stmts(self):
        # stmts -> stmts stmt | ε
        while self.la() in ("{",) or isinstance(self.la(), IdTok):
            self.stmt()

    def stmt(self):
        # stmt -> block | factor ';' { print("; "); }
        if self.la() == "{":
            self.block()
        else:
            self.factor()
            assert self.la() == ";"; self.eat()
            print_act("; ")

    def factor(self):
        # factor -> id { s = top.get(id.lexeme); print(id.lexeme: type); }
        ident = self.la(); self.eat()
        s = self.top.get(ident.lexeme)
        typ = s.type if s is not None else "???"
        print_act(f"{ident.lexeme}: {typ}")

# --------------------------------------------
# Example usage
# --------------------------------------------
if __name__ == "__main__":
    # Example program:
    # {
    #   int x;
    #   x;
    #   {
    #     float x;
    #     x;
    #   }
    #   x;
    # }

    tokens = [
        "{",
        TypeTok("int"),   IdTok("x"), ";",
        IdTok("x"), ";",
        "{",
        TypeTok("float"), IdTok("x"), ";",
        IdTok("x"), ";",
        "}",
        IdTok("x"), ";",
        "}"
    ]

    parser = DemoParser(tokens)
    parser.program()
    print()  # newline
