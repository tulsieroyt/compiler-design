import pandas as pd


def compute_first_sets(grammar):
    """
    Computes the FIRST sets for all non-terminals in a grammar.
    """
    first_sets = {nt: set() for nt in grammar}
    terminals = set()
    for nt in grammar:
        for production in grammar[nt]:
            for symbol in production:
                if symbol not in grammar:
                    terminals.add(symbol)

    while True:
        updated = False
        for nt, productions in grammar.items():
            for production in productions:
                if not production or production == ['ε']:
                    if 'ε' not in first_sets[nt]:
                        first_sets[nt].add('ε')
                        updated = True
                    continue

                for symbol in production:
                    is_terminal = symbol not in grammar

                    if is_terminal:
                        if symbol not in first_sets[nt]:
                            first_sets[nt].add(symbol)
                            updated = True
                        break

                    before = len(first_sets[nt])
                    first_sets[nt].update(first_sets[symbol] - {'ε'})
                    if len(first_sets[nt]) > before:
                        updated = True

                    if 'ε' not in first_sets[symbol]:
                        break
                else:
                    if 'ε' not in first_sets[nt]:
                        first_sets[nt].add('ε')
                        updated = True

        if not updated:
            break

    return first_sets, terminals


def compute_follow_sets(grammar, first_sets, start_symbol):
    """
    Computes the FOLLOW sets for all non-terminals in a grammar.
    """
    follow_sets = {nt: set() for nt in grammar}
    follow_sets[start_symbol].add('$')

    while True:
        updated = False
        for nt, productions in grammar.items():
            for production in productions:
                trailer = follow_sets[nt].copy()
                for i in range(len(production) - 1, -1, -1):
                    symbol = production[i]
                    if symbol in grammar:
                        before = len(follow_sets[symbol])
                        follow_sets[symbol].update(trailer)
                        if len(follow_sets[symbol]) > before:
                            updated = True

                        if 'ε' in first_sets[symbol]:
                            trailer.update(first_sets[symbol] - {'ε'})
                        else:
                            trailer = first_sets[symbol].copy()
                    else:
                        trailer = {symbol}
        if not updated:
            break

    return follow_sets


def create_parsing_table(grammar, first_sets, follow_sets, terminals):
    """
    Creates the LL(1) predictive parsing table.
    """
    terminals_with_dollar = terminals.union({'$'}) - {'ε'}
    table = {nt: {t: "" for t in terminals_with_dollar} for nt in grammar}

    for nt, productions in grammar.items():
        for production in productions:
            first_of_prod = set()
            for symbol in production:
                if symbol not in grammar:
                    first_of_prod.add(symbol)
                    break
                else:
                    first_of_prod.update(first_sets[symbol] - {'ε'})
                    if 'ε' not in first_sets[symbol]:
                        break
            else:
                first_of_prod.add('ε')

            for terminal in first_of_prod - {'ε'}:
                rule_str = f"{nt} -> {' '.join(production)}"
                if table[nt][terminal] != "":
                    print(f"Conflict at Table[{nt}, {terminal}]!")
                table[nt][terminal] = rule_str

            if 'ε' in first_of_prod:
                for terminal in follow_sets[nt]:
                    rule_str = f"{nt} -> ε"
                    if table[nt][terminal] != "":
                        print(f"Conflict at Table[{nt}, {terminal}]!")
                    table[nt][terminal] = rule_str

    return table


# --- Main Execution ---

# 1. Define the Grammar
grammar = {
    'E': [['T', 'E\'']],
    'E\'': [['+', 'T', 'E\''], ['ε']],
    'T': [['F', 'T\'']],
    'T\'': [['*', 'F', 'T\''], ['ε']],
    'F': [['(', 'E', ')'], ['id']]
}
start_symbol = 'E'

# 2. Compute FIRST and FOLLOW sets
first_sets, terminals = compute_first_sets(grammar)
follow_sets = compute_follow_sets(grammar, first_sets, start_symbol)

# 3. Create the Parsing Table
parsing_table = create_parsing_table(grammar, first_sets, follow_sets, terminals)

# Print results
print("--- FIRST Sets ---")
for nt, f_set in first_sets.items():
    print(f"FIRST({nt}) = {f_set}")

print("\n--- FOLLOW Sets ---")
for nt, f_set in follow_sets.items():
    print(f"FOLLOW({nt}) = {f_set}")

print("\n--- Predictive Parsing Table (in specified order) ---")

# Define the desired column order
column_order = ['id', '+', '*', '(', ')', '$']

# Create the DataFrame
df = pd.DataFrame(parsing_table).T

# Reorder the columns to match the desired order
df = df[column_order]

# Fill empty cells with "Error" for clarity
df.fillna("Error", inplace=True)
print(df)