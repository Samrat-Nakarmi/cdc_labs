from itertools import takewhile

print("\nSamrat Nakarmi")
print("Roll: 1230\n")

def groupby(rules):
    d = {}
    for rule in rules:
        d.setdefault(rule[0], []).append(rule)
    return d

def prefix(x):
    return len(set(x)) == 1

alphabetset = [
    "A'", "B'", "C'", "D'", "E'", "F'", "G'", "H'", "I'", "J'", "K'", "L'", "M'", "N'",
    "O'", "P'", "Q'", "R'", "S'", "T'", "U'", "V'", "W'", "X'", "Y'", "Z'"
]

# s = "S->iEtS|iEtSeS|a"
s = "S->abX|abY|abZ "

split = s.split("->")
starting = split[0]
rules = split[1].split("|")

grouped = groupby(rules)

final_rules = []
new_rules = {}

used = set()

for k, group in grouped.items():
    if len(group) <= 1:
        continue

    r = [l[0] for l in takewhile(prefix, zip(*group))]
    common_prefix = ''.join(r)

    if not common_prefix:
        continue

    new_nonterminal = alphabetset.pop()
    final_rules.append(f"{starting}->{common_prefix}{new_nonterminal}")
    suffixes = [rule[len(common_prefix):] or "\u03F5" for rule in group]
    new_rules[new_nonterminal] = suffixes
    used.update(group)

unfactored = [rule for rule in rules if rule not in used]
if unfactored:
    merged = f"{starting}->" + "|".join(
        [f"{rule}" for rule in [fr[len(starting)+2:] if fr.startswith(starting + "->") else fr for fr in unfactored]]
    )
    final_rules.append(merged)

s_rules = [rule.split("->")[1] for rule in final_rules if rule.startswith(starting + "->")]
merged_s_rule = f"{starting}->" + "|".join(s_rules)
print(merged_s_rule)

for k, v in new_rules.items():
    v_sorted = sorted(v, key=lambda x: x == "ε")
    print(f"{k}->" + "|".join(v_sorted))
