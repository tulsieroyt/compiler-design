# === Program A: Lookahead code with sentinels (fixed) ===

class DoubleBuffer:
    EOF = "\0"

    def __init__(self, text, N=8):
        self.text = text
        self.N = N
        self.src = 0                               # position in original text
        self.buf = [[""] * (N + 1), [""] * (N + 1)]# two buffers with sentinel slot
        self.active = 0                            # 0 => first buffer, 1 => second buffer
        self.forward = 0                           # index inside active buffer
        self.lexemeBegin = 0                       # for faithfulness

        # IMPORTANT: initialize 'loaded' BEFORE calling _load()
        self.loaded = [False, False]

        # Load only the first buffer at start
        self._load(0)

    def _load(self, which: int):
        # Fill up to N chars from source; if run out, place EOF *inside* buffer
        i = 0
        while i < self.N and self.src < len(self.text):
            self.buf[which][i] = self.text[self.src]
            self.src += 1
            i += 1
        if i < self.N:
            # true end-of-input inside the payload
            self.buf[which][i] = self.EOF
            for j in range(i + 1, self.N):
                self.buf[which][j] = ""
        # end-of-buffer sentinel at index N
        self.buf[which][self.N] = self.EOF
        self.loaded[which] = True

    def next_char(self):
        ch = self.buf[self.active][self.forward]   # *forward
        self.forward += 1                           # ++

        if ch != self.EOF:
            return ch

        # We hit EOF symbol; check if it's the end-of-buffer sentinel
        if self.forward - 1 == self.N:
            # end-of-buffer => switch buffer
            if self.active == 0:
                print("reload second buffer;")
                print("forward = beginning of second buffer;")
                self.active = 1
                if not self.loaded[1]:
                    self._load(1)     # load it only now
                self.forward = 0
            else:
                print("reload first buffer;")
                print("forward = beginning of first buffer;")
                self.active = 0
                if not self.loaded[0]:
                    self._load(0)
                self.forward = 0
            # after switching (and loading if needed), return next char
            return self.next_char()
        else:
            # true EOF placed inside the buffer payload
            print("/* eof within a buffer marks the end of input */")
            print("terminate lexical analysis;")
            return None

def main():
    print("=== Program A: Lookahead with sentinels ===")
    s = input("Enter source text (e.g., E = M**C**2): ")
    db = DoubleBuffer(s, N=8)
    out = []
    while True:
        c = db.next_char()
        if c is None:
            break
        out.append(c)
    print("Scanned text:", "".join(out))

if __name__ == "__main__":
    main()
