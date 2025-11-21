'''gram = {
	"E":["E+T","T"],
	"T":["T*F","F"],
	"F":["(E)","id"]
}
'''

# Sample grammar
# grammar = {
#     "S": [["A", "a"], ["b"]],
#     "A": [["S", "c"], ["d"]]
# }

grammar = {
    "E": [["E", "+", "T"], ["T"]],
    "T": [["T", "*", "F"], ["F"]],
    "F": [["(", "E", ")"], ["id"]]
}


def remove_direct_left_recursion(non_terminal, productions):
    alpha = []
    beta = []
    for prod in productions:
        if prod[0] == non_terminal:
            alpha.append(prod[1:] + [non_terminal + "'"])
        else:
            beta.append(prod + [non_terminal + "'"])
    new_productions = {non_terminal: beta}
    new_productions[non_terminal + "'"] = alpha + [["ε"]]
    return new_productions

def check_indirect_recursion(grammar, start, current, visited=None):
    if visited is None:
        visited = set()
    if current in visited:
        return False
    visited.add(current)

    if current not in grammar:
        return False
    for prod in grammar[current]:
        if prod[0] == start:
            return True
        if prod[0] in grammar:
            if check_indirect_recursion(grammar, start, prod[0], visited):
                return True
    return False

def substitute(grammar, A, B):
    new_prods = []
    for prod in grammar[A]:
        if prod[0] == B:
            for prodB in grammar[B]:
                new_prods.append(prodB + prod[1:])
        else:
            new_prods.append(prod)
    grammar[A] = new_prods
    return grammar

def eliminate_left_recursion(grammar):
    non_terminals = list(grammar.keys())
    updated_grammar = {nt: [prod[:] for prod in grammar[nt]] for nt in grammar}

    for i in range(len(non_terminals)):
        for j in range(i):
            Ai = non_terminals[i]
            Aj = non_terminals[j]
            updated_grammar = substitute(updated_grammar, Ai, Aj)
        Ai_prods = updated_grammar[non_terminals[i]]
        if any(prod[0] == non_terminals[i] for prod in Ai_prods):
            new_prods = remove_direct_left_recursion(non_terminals[i], Ai_prods)
            updated_grammar.pop(non_terminals[i])
            updated_grammar.update(new_prods)
        else:
            updated_grammar[non_terminals[i]] = Ai_prods
    return updated_grammar


def compute_first(grammar):
    firsts = {}

    def first(symbol, visited=None):
        if visited is None:
            visited = set()
        if symbol in visited:
            return set()
        visited.add(symbol)

        if symbol not in grammar:
            return {symbol}

        result = set()
        for prod in grammar[symbol]:
            if prod == ["ε"]:
                result.add("ε")
            else:
                for sym in prod:
                    sym_first = first(sym, visited.copy())
                    result.update(sym_first - {"ε"})
                    if "ε" not in sym_first:
                        break
                else:
                    result.add("ε")
        return result

    for non_terminal in grammar:
        firsts[non_terminal] = first(non_terminal)
    return firsts


def compute_follow(grammar, firsts):
    follows = {nt: set() for nt in grammar}
    start_symbol = list(grammar.keys())[0]
    follows[start_symbol].add('$')

    changed = True
    while changed:
        changed = False
        for head in grammar:
            for prod in grammar[head]:
                for i in range(len(prod)):
                    symbol = prod[i]
                    if symbol in grammar:
                        follow_before = follows[symbol].copy()

                        # Look ahead to the next symbol
                        if i + 1 < len(prod):
                            next_sym = prod[i + 1]
                            if next_sym in grammar:
                                first_of_next = firsts[next_sym]
                                follows[symbol].update(first_of_next - {"ε"})
                                if "ε" in first_of_next:
                                    follows[symbol].update(follows[head])
                            else:
                                follows[symbol].add(next_sym)
                        else:
                            follows[symbol].update(follows[head])

                        if follow_before != follows[symbol]:
                            changed = True
    return follows


new_grammar = eliminate_left_recursion(grammar)

print("\nSamrat Nakarmi")
print("Roll: 1230\n")

print("Grammar after removing left recursion:")
for nt in new_grammar:
    print(f"{nt} -> {' | '.join([''.join(p) for p in new_grammar[nt]])}")

firsts = compute_first(new_grammar)
print("\nFIRST sets:")
for nt in firsts:
    print(f"First({nt}) = {{ {', '.join(firsts[nt])} }}")

follows = compute_follow(new_grammar, firsts)
print("\nFOLLOW sets:")
for nt in follows:
    print(f"Follow({nt}) = {{ {', '.join(follows[nt])} }}")
