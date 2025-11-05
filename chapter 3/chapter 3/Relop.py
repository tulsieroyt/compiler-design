# === Program B: getRelop() exactly as Fig. 3.18 sketch ===

class InputMgr:
    def __init__(self, s):
        self.s = s
        self.lexemeBegin = 0
        self.forward = 0

    def nextChar(self):
        if self.forward >= len(self.s):
            return None
        ch = self.s[self.forward]
        self.forward += 1
        return ch

    def retract(self):
        if self.forward > 0:
            self.forward -= 1

    def fail(self):
        # reset forward to lexemeBegin so another diagram could try
        self.forward = self.lexemeBegin

    def lexeme(self):
        return self.s[self.lexemeBegin:self.forward]

def getRelop(text):
    TOKEN = {"name": "RELOP", "attribute": None, "lexeme": ""}
    mgr = InputMgr(text)
    state = 0

    while True:  # while(1) { switch(state) { ... } }
        if state == 0:
            c = mgr.nextChar()
            if c == '<':
                state = 1
            elif c == '=':
                state = 5
            elif c == '>':
                state = 6
            else:
                mgr.fail()  # /* lexeme is not a relop */
                print("fail(); /* lexeme is not a relop */")
                return None
        elif state == 1:
            c = mgr.nextChar()
            if c == '=':
                TOKEN["attribute"] = "LE"
                TOKEN["lexeme"] = mgr.lexeme()
                print("return(RELOP, LE);")
                return TOKEN
            elif c == '>':
                TOKEN["attribute"] = "NE"
                TOKEN["lexeme"] = mgr.lexeme()
                print("return(RELOP, NE);")
                return TOKEN
            else:
                # case 8 in sketch
                print("case 8: retract();")
                mgr.retract()
                TOKEN["attribute"] = "LT"
                TOKEN["lexeme"] = mgr.lexeme()
                print("retToken.attribute = LT;")
                print("return(retToken);")
                return TOKEN
        elif state == 5:
            TOKEN["attribute"] = "EQ"
            TOKEN["lexeme"] = mgr.lexeme()
            print("return(RELOP, EQ);")
            return TOKEN
        elif state == 6:
            c = mgr.nextChar()
            if c == '=':
                TOKEN["attribute"] = "GE"
                TOKEN["lexeme"] = mgr.lexeme()
                print("return(RELOP, GE);")
                return TOKEN
            else:
                print("case 8: retract();")
                mgr.retract()
                TOKEN["attribute"] = "GT"
                TOKEN["lexeme"] = mgr.lexeme()
                print("retToken.attribute = GT;")
                print("return(retToken);")
                return TOKEN

def main():
    print("=== Program B: getRelop() ===")
    s = input("Enter text starting with a relop (e.g., <=, <>, =, >, >=, <): ")
    tok = getRelop(s)
    if tok is None:
        print("Result: FAIL (not a relational operator).")
    else:
        print(f"Token: {tok['name']}, Attribute: {tok['attribute']}, Lexeme: '{tok['lexeme']}'")

if __name__ == "__main__":
    main()
