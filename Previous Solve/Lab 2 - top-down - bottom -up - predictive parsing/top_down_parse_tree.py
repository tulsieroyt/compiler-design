# Node class to build the parse tree structure
class Node:
    def __init__(self, value, children=None):
        self.value = value
        self.children = children if children is not None else []

    def add_child(self, node):
        self.children.append(node)


# Function to print the parse tree in a readable format
def print_tree(node, prefix="", is_last=True):
    """Prints the tree structure starting from a given node."""
    print(prefix + ("└── " if is_last else "├── ") + str(node.value))
    children_count = len(node.children)
    for i, child in enumerate(node.children):
        extension = "    " if is_last else "│   "
        print_tree(child, prefix + extension, i == children_count - 1)



parsing_table = {
    'E': {
        'id': ['T', 'E\''],
        '(': ['T', 'E\'']
    },
    'E\'': {
        '+': ['+', 'T', 'E\''],
        ')': ['ε'],
        '$': ['ε']
    },
    'T': {
        'id': ['F', 'T\''],
        '(': ['F', 'T\'']
    },
    'T\'': {
        '+': ['ε'],
        '*': ['*', 'F', 'T\''],
        ')': ['ε'],
        '$': ['ε']
    },
    'F': {
        'id': ['id'],
        '(': ['(', 'E', ')']
    }
}


# The main function for top-down predictive parsing
def predictive_parser(input_string):
    """
    Implements a top-down predictive parser that also builds and prints a parse tree.
    """
    print(f"Starting Top-Down Parsing for input: '{input_string}'\n")

    # 1. Tokenize the input and add the end-of-input marker '$'
    tokens = input_string.split()
    tokens.append('$')

    # 2. Initialize the stack with the start symbol and '$'
    stack = ['$', 'E']

    # Create the root of the parse tree
    root = Node('E')
    # This stack will hold references to the non-terminal nodes in the tree
    node_stack = [root]

    # Pointer to the current input token
    token_index = 0

    print("Derivation Steps:")
    print("-----------------")
    print("E")  # Starting point of derivation

    # 3. Main parsing loop
    while len(stack) > 1:  # Loop until stack is empty (only '$' remains)
        stack_top = stack[-1]
        current_token = tokens[token_index]

        # Case 1: Top of the stack is a terminal
        if stack_top not in parsing_table:
            if stack_top == current_token:
                # Match found! Pop from stack and advance input pointer
                stack.pop()
                token_index += 1
            else:
                print(f"\nError: Mismatch! Expected '{stack_top}', but got '{current_token}'")
                return None

        # Case 2: Top of the stack is a non-terminal
        else:
            current_node = node_stack.pop()  # Get the current non-terminal node from the tree stack

            # Look up the production rule in the parsing table
            if current_token in parsing_table[stack_top]:
                production = parsing_table[stack_top][current_token]

                # Print the derivation step
                # A bit complex to represent the full string, so we show the rule used
                print(f"Using rule: {stack_top} -> {' '.join(production)}")

                # Pop the non-terminal from the stack
                stack.pop()

                # Push the production rule onto the stack in reverse order
                # and create children for the current tree node
                if production != ['ε']:
                    children_nodes = []
                    for symbol in reversed(production):
                        stack.append(symbol)
                        children_nodes.insert(0, Node(symbol))

                    # Link children to the parent node
                    for child in children_nodes:
                        current_node.add_child(child)

                    # Add new non-terminal nodes to the node_stack for future expansion
                    for child in reversed(children_nodes):
                        if child.value in parsing_table:  # If it's a non-terminal
                            node_stack.append(child)

                else:  # Handle epsilon production
                    current_node.add_child(Node('ε'))

            else:
                print(f"\nError: No rule in parsing table for Non-Terminal '{stack_top}' and Token '{current_token}'")
                return None

    # 4. Check if parsing was successful
    if tokens[token_index] == '$':
        print("\nParsing successful! The input string is valid.")
        return root
    else:
        print("\nError: Input string was not fully consumed.")
        return None


# --- Main execution ---
input_str = "id * id"
parse_tree_root = predictive_parser(input_str)

if parse_tree_root:
    print("\nGenerated Parse Tree:")
    print("---------------------")
    print_tree(parse_tree_root)