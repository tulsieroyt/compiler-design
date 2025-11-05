class Token:
    def __init__(self, tag, lexeme):
        self.tag = tag      # "TRUE", "FALSE", or "ID"
        self.lexeme = lexeme

KEYWORDS = {"true": "TRUE", "false": "FALSE"}

def read_word_simple(s):
    """
    Read a word starting at s[0]:
      - First char must be a letter
      - Then zero or more letters/digits
    Returns: (token, rest_of_string)
    """
    if not s:
        raise ValueError("Empty input")
    if not s[0].isalpha():
        raise ValueError(f"First char must be a letter, got {s[0]!r}")

    i = 1
    while i < len(s) and (s[i].isalpha() or s[i].isdigit()):
        i += 1

    word = s[:i]
    rest = s[i:]
    tag = KEYWORDS.get(word, "ID")
    return Token(tag, word), rest

if __name__ == "__main__":
    # Fixed examples (no user input needed)
    samples = [
        "true",
        "false",
        "foo123",
        "true2",
        "Bar7",
        "foo123=9",     # shows leftover
        "abc def",      # shows leftover space + text
        "x1+y2",        # shows leftover operator
    ]

    for s in samples:
        tok, rest = read_word_simple(s)
        # --- super easy output ---
        if rest:
            print(f"{tok.lexeme} => {tok.tag}   (rest={rest!r})")
        else:
            print(f"{tok.lexeme} => {tok.tag}")
