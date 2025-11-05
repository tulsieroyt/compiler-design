# bottom_up_parse_tree_fixed_full.py

# Node class for building the parse tree
class Node:
    def __init__(self, value, children=None):
        self.value = value
        self.children = children if children is not None else []

def print_tree(node, prefix="", is_last=True):
    """Pretty print the parse tree"""
    print(prefix + ("└── " if is_last else "├── ") + str(node.value))
    children_count = len(node.children)
    for i, child in enumerate(node.children):
        extension = "    " if is_last else "│   "
        print_tree(child, prefix + extension, i == children_count - 1)

# Grammar rules for bottom-up parsing
grammar = {
    1: ('E', ['E', '+', 'T']),
    2: ('E', ['T']),
    3: ('T', ['T', '*', 'F']),
    4: ('T', ['F']),
    5: ('F', ['(', 'E', ')']),
    6: ('F', ['id'])
}

def bottom_up_parser(input_string):
    """Bottom-up (shift-reduce) parser with parse tree generation and correct operator precedence."""
    print(f"Starting Bottom-Up Parsing for input: '{input_string}'\n")

    # Tokenize input and append end marker
    tokens = input_string.split()
    tokens.append('$')

    stack = []
    node_stack = []
    index = 0

    print("Parsing Steps:")
    print("--------------")

    while True:
        reduced = False

        # Try to reduce using grammar rules in correct precedence order
        for rule_num, (lhs, rhs) in grammar.items():
            rhs_len = len(rhs)
            if len(stack) >= rhs_len and stack[-rhs_len:] == rhs:
                # Precedence control: don't reduce E -> T if next token is '*' or '/'
                if rule_num == 2 and index < len(tokens) and tokens[index] in ['*', '/']:
                    continue

                print(f"Reduce using Rule {rule_num}: {lhs} -> {' '.join(rhs)}")

                # Pop RHS from stack and corresponding nodes
                children = []
                for _ in range(rhs_len):
                    stack.pop()
                    children.insert(0, node_stack.pop())  # left-to-right

                # Push LHS to stack
                stack.append(lhs)
                node_stack.append(Node(lhs, children))
                reduced = True
                break  # one reduction at a time

        if not reduced:
            # Shift
            current_token = tokens[index]
            print(f"Shift: {current_token}")
            stack.append(current_token)
            node_stack.append(Node(current_token))
            index += 1

            if current_token == '$':
                # Check for final parse success
                if len(stack) == 2 and stack[0] == 'E' and stack[1] == '$':
                    print("\nParsing successful! The input string is valid.")
                    return node_stack[0]
                else:
                    print("\nError: Parsing failed — stack does not match ['E', '$'].")
                    return None

# --- Main Execution ---
if __name__ == "__main__":
    input_str = "id * id"  # Change input here if needed
    parse_tree_root = bottom_up_parser(input_str)

    if parse_tree_root:
        print("\nGenerated Parse Tree:")
        print("---------------------")
        print_tree(parse_tree_root)
