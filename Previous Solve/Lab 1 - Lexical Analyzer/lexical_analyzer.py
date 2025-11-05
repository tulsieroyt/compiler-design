import re

# Define token patterns using regular expressions
token_patterns = [
    ('COMMENT_MULTI', r'/\*[\s\S]*?\*/'),          # Multi-line comments
    ('COMMENT_SINGLE', r'//.*'),                   # Single-line comments
    ('KEYWORD', r'\b(int|float|if|else|for|while|return|char|double|void|long|short)\b'),  # C keywords
    ('IDENTIFIER', r'\b[A-Za-z_][A-Za-z0-9_]*\b'), # Identifiers
    ('FLOAT_CONST', r'\b\d+\.\d+\b'),              # Floating point constants
    ('INT_CONST', r'\b\d+\b'),                     # Integer constants
    ('OPERATOR', r'==|!=|<=|>=|\+\+|--|[-+*/%=&|<>!]'),  # Operators
    ('DELIMITER', r'[(){}\[\],;]'),                # Delimiters and brackets
    ('NEWLINE', r'\n'),                            # Newline
    ('WHITESPACE', r'[ \t]+'),                     # Spaces and tabs
]

# Combine all patterns into one big regex
token_regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in token_patterns)

def lexical_analyzer(code):
    tokens = []
    for match in re.finditer(token_regex, code):
        kind = match.lastgroup
        value = match.group()
        if kind in ['WHITESPACE', 'NEWLINE']:
            continue  # Ignore whitespace and newlines
        tokens.append((kind, value))
    return tokens


# ---------- Example ----------
source_code = '''
int main() {
    int a = 10;
    float b = 5.5;
    // This is a single-line comment
    a = a + b;
    /* Multi-line
       Comment */
    return 0;
}
'''

# Run the lexer
tokens = lexical_analyzer(source_code)

# Display tokens
print("TOKENS:")
for token in tokens:
    print(token)
