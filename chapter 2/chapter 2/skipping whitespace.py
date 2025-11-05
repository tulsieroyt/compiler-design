def make_reader(s):
    it = iter(s)
    def read_char(peek_only=False):
        # peek_only is ignored here but kept to match some lexer designs
        try:
            return next(it)
        except StopIteration:
            return None
    return read_char

def skip_whitespace(peek, read_char, line_ref):
    while True:
        ch = read_char()
        if ch is None:         # EOF
            return None
        if ch in (' ', '\t'):  # skip blanks/tabs
            continue
        elif ch == '\n':       # count newlines
            line_ref[0] += 1
        else:
            return ch

# Examples
line = [1]

# 1) Leading spaces/tabs, then 'a'
rc = make_reader("   \t  a+1")
print(skip_whitespace(None, rc, line))  # -> 'a'
print("line:", line[0])                 # -> 1 (no newline skipped)

# 2) Newlines then an identifier start
line = [1]
rc = make_reader("\n\n   \tX42")
print(skip_whitespace(None, rc, line))  # -> 'X'
print("line:", line[0])                 # -> 3 (two newlines counted)

# 3) Only whitespace to EOF
line = [10]
rc = make_reader(" \t \n \t  \n  ")
print(skip_whitespace(None, rc, line))  # -> None (EOF reached)
print("line:", line[0])                 # -> 12 (two more newlines counted)
