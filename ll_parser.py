from collections import defaultdict

EPSILON = "ε"

def compute_first(productions):
    first = defaultdict(set)

    def is_terminal(sym):
        return sym not in productions and sym != "ε"

    changed = True
    while changed:
        changed = False
        for A, rules in productions.items():
            for rule in rules:
                if rule == ["ε"]:
                    if "ε" not in first[A]:
                        first[A].add("ε")
                        changed = True
                    continue

                for symbol in rule:
                    before = len(first[A])
                    if is_terminal(symbol):
                        first[A].add(symbol)
                        break
                    else:
                        first[A].update(x for x in first[symbol] if x != "ε")
                        if "ε" not in first[symbol]:
                            break
                else:  # for-else: all symbols had ε
                    first[A].add("ε")
                    changed = changed or (before != len(first[A]))
    return first


def compute_follow(productions, first, start_symbol):
    follow = defaultdict(set)
    follow[start_symbol].add("$")  # $ is input end marker

    changed = True
    while changed:
        changed = False
        for A, rules in productions.items():
            for rule in rules:
                trailer = follow[A].copy()
                for symbol in reversed(rule):
                    if symbol in productions:
                        before = len(follow[symbol])
                        follow[symbol].update(trailer)
                        if "ε" in first[symbol]:
                            trailer.update(first[symbol] - {"ε"})
                        else:
                            trailer = first[symbol].copy()
                        if before != len(follow[symbol]):
                            changed = True
                    else:
                        trailer = {symbol}
    return follow


def build_parsing_table(productions, first, follow):
    table = defaultdict(dict)

    for A, rules in productions.items():
        for rule in rules:
            first_of_rule = compute_first_of_string(rule, first)
            for terminal in first_of_rule - {"ε"}:
                table[A][terminal] = rule
            if "ε" in first_of_rule:
                for terminal in follow[A]:
                    table[A][terminal] = rule
    return table

def print_parsing_table(parsing_table, non_terminals, terminals):
    # Header
    print(f"{'NT/T':<8}", end="")
    for t in terminals + ["$"]:
        print(f"{t:<15}", end="")
    print()

    for nt in non_terminals:
        print(f"{nt:<8}", end="")
        for t in terminals + ["$"]:
            prod = parsing_table.get(nt, {}).get(t, "")
            if prod:
                prod_str = " ".join(prod)
            else:
                prod_str = ""
            print(f"{prod_str:<15}", end="")
        print()


def compute_first_of_string(symbols, first):
    result = set()
    for sym in symbols:
        if sym == "ε":
            result.add("ε")
            break
        elif sym not in first:
            result.add(sym)
            break
        else:
            result |= (first[sym] - {"ε"})
            if "ε" not in first[sym]:
                break
    else:
        result.add("ε")
    return result

def ll1_parse(input_tokens, productions, parsing_table, start_symbol):
    stack = ["$", start_symbol]
    input_tokens.append("$")

    index = 0
    while stack:
        top = stack.pop()
        current = input_tokens[index]

        if top == current == "$":
            print("Input accepted!")
            return True
        elif top == current:
            index += 1  # match terminal
        elif top in productions:  # non-terminal
            if current in parsing_table[top]:
                production = parsing_table[top][current]
                if production != ["ε"]:
                    for sym in reversed(production):
                        stack.append(sym)
                print(f"Output: {top} -> {' '.join(production)}")
            else:
                print(f"Error: no rule for {top} with lookahead {current}")
                return False
        else:
            print(f"Error: terminal mismatch. Stack top: {top}, Input: {current}")
            return False
    return False

if __name__ == "__main__":
    print("\nSamrat Nakarmi")
    print("Roll: 1230\n")

    productions = {
        "E": [["T", "E'"]],
        "E'": [["+", "T", "E'"], ["ε"]],
        "T": [["F", "T'"]],
        "T'": [["*", "F", "T'"], ["ε"]],
        "F": [["(", "E", ")"], ["id"]]
    }
    # productions = {
    #     "S": [["A"]],
    #     "A": [["a", "B", "A'"]],
    #     "A'": [["d", "A'"], ["ε"]],
    #     "B": [["b", "B", "C"], ["f"]],
    #     "C": [["g"]]
    # }

    start_symbol = "E"
    first = compute_first(productions)
    follow = compute_follow(productions, first, start_symbol)
    table = build_parsing_table(productions, first, follow)

    terminals = set()
    for rules in productions.values():
        for rule in rules:
            for sym in rule:
                if sym not in productions and sym != EPSILON:
                    terminals.add(sym)
    terminals = sorted(terminals)

    non_terminals = sorted(productions.keys())

    print_parsing_table(table, non_terminals, terminals)

    print("FIRST sets:")
    for k, v in first.items():
        print(f"{k}: {v}")
    print("\nFOLLOW sets:")
    for k, v in follow.items():
        print(f"{k}: {v}")
    print("\nParsing Table:")
    for nt, rules in table.items():
        for term, prod in rules.items():
            print(f"M[{nt}, {term}] = {' '.join(prod)}")

    # Example input tokens to parse (space separated)
    input_tokens = "id + id * id".split()
    # input_tokens = "a b f g".split()
    print("\nParsing input:", input_tokens)
    ll1_parse(input_tokens, productions, table, start_symbol)
