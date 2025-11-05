# === Program A: Lookahead with sentinels (Fig. 3.5) + optional twists ===

# Toggle these:
INSERT_BOUNDARY_MARKER = True   # Twist A: put '|' in output on buffer switch
REPORT_EXPONENT_TOKENS = True   # Twist B: detect '**' and report positions

class DoubleBuffer:
    EOF = "\0"

    def __init__(self, text, N=8):
        self.text = text
        self.N = N
        self.src = 0  # position in original text
        self.buf = [[""] * (N + 1), [""] * (N + 1)]  # two buffers, with sentinel slot
        self.active = 0      # 0 => first buffer, 1 => second buffer
        self.forward = 0     # index inside active buffer
        self.lexemeBegin = 0 # kept for faithfulness
        self.reload_count = 0
        self._load(0)
        self._load(1)

    def _load(self, which):
        # fill up to N chars; if run out, place EOF *inside* buffer
        i = 0
        while i < self.N and self.src < len(self.text):
            self.buf[which][i] = self.text[self.src]
            self.src += 1
            i += 1
        if i < self.N:
            # true end-of-input inside this buffer
            self.buf[which][i] = self.EOF
            for j in range(i + 1, self.N):
                self.buf[which][j] = ""
        # end-of-buffer sentinel at index N
        self.buf[which][self.N] = self.EOF

    def next_char(self):
        ch = self.buf[self.active][self.forward]  # *forward
        self.forward += 1                          # ++
        if ch != self.EOF:
            return ch

        # hit EOF symbol
        if self.forward - 1 == self.N:
            # end-of-buffer sentinel → swap buffers
            self.reload_count += 1
            if self.active == 0:
                print("reload second buffer;")
                print("forward = beginning of second buffer;")
                self._load(1)
                self.active = 1
                self.forward = 0
            else:
                print("reload first buffer;")
                print("forward = beginning of first buffer;")
                self._load(0)
                self.active = 0
                self.forward = 0
            return self.next_char()
        else:
            # true EOF was placed inside buffer
            print("/* eof within a buffer marks the end of input */")
            print("terminate lexical analysis;")
            return None

def main():
    print("=== Program A: Lookahead with sentinels (with optional twists) ===")
    s = input("Enter source text (e.g., E = M**C**2): ")
    db = DoubleBuffer(s, N=8)

    out = []
    last_char = None
    exponent_starts = []  # for Twist B

    current_buffer = db.active

    while True:
        c = db.next_char()
        if c is None:
            break

        # Twist A: when buffer switches, insert a '|' marker in output
        if INSERT_BOUNDARY_MARKER and db.active != current_buffer:
            out.append('|')  # visual boundary
            current_buffer = db.active

        out.append(c)

        # Twist B: detect '**' and remember start index
        if REPORT_EXPONENT_TOKENS:
            if last_char == '*' and c == '*':
                # start index is len(out)-2 (in the composed output, excluding future chars)
                # But if we inserted a '|' marker just now, it’s still part of 'out'—that’s fine:
                # we want the position *in displayed output*.
                exponent_starts.append(len(out) - 2)
        last_char = c

    scanned = "".join(out)
    print("\nScanned text:", scanned)
    print(f"Buffer reloads: {db.reload_count}")

    if REPORT_EXPONENT_TOKENS:
        if exponent_starts:
            # show positions 0-based in the final displayed string
            print("Found exponent operator '**' at output indices:", exponent_starts)
        else:
            print("No '**' exponent operator found.")

if __name__ == "__main__":
    main()
