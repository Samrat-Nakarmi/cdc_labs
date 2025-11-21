gram = {
	"S":["CC"],
	"C":["aC","d"]
}
start = "S"
terms = ["a","d","$"]


# gram = {
#     "S": ["cAd"],
#     "A": ["ab", "e"]
# }

# start = "S"
# terms = ["a", "b", "c", "d", "e", "$"]

print("\nSamrat Nakarmi")
print("Roll: 1230\n")

non_terms = []
for i in gram:
    non_terms.append(i)
gram["S'"] = [start]

new_row = {}
for i in terms + non_terms:
    new_row[i] = ""

non_terms += ["S'"]

# State table
stateTable = []

def Closure(term, I):
    if term in non_terms:
        for i in gram[term]:
            I += [(term, "." + i)]
    I = list(dict.fromkeys(I))  # Remove duplicates while preserving order
    for i in I:
        if "." != i[1][-1] and i[1][i[1].index(".") + 1] in non_terms and i[1][i[1].index(".") + 1] != term:
            I += Closure(i[1][i[1].index(".") + 1], [])
    return sorted(I)  # Sort to ensure consistent order

Is = sorted(Closure("S'", []))  # Ensure consistent order

countI = 0
omegaList = [set(Is)]

while countI < len(omegaList):
    newrow = dict(new_row)
    vars_in_I = []
    Is = sorted(omegaList[countI])  # Ensure consistent order
    countI += 1
    for i in Is:
        if i[1][-1] != ".":
            indx = i[1].index(".")
            vars_in_I += [i[1][indx + 1]]
    vars_in_I = sorted(set(vars_in_I))  # Sort and remove duplicates

    for i in vars_in_I:
        In = []
        for j in Is:
            if "." + i in j[1]:
                rep = j[1].replace("." + i, i + ".")
                In += [(j[0], rep)]
        if (In[0][1][-1] != "."):
            temp = set(sorted(Closure(i, In)))  # Ensure consistent order
            if temp not in omegaList:
                omegaList.append(temp)
            if i in non_terms:
                newrow[i] = str(omegaList.index(temp))
            else:
                newrow[i] = "s" + str(omegaList.index(temp))
        else:
            temp = set(sorted(In))  # Ensure consistent order
            if temp not in omegaList:
                omegaList.append(temp)
            if i in non_terms:
                newrow[i] = str(omegaList.index(temp))
            else:
                newrow[i] = "s" + str(omegaList.index(temp))

    stateTable.append(newrow)

print("\n\nList of I's\n")
for i in omegaList:
    print(f'I{omegaList.index(i)}: {i}')

# Populate replace elements in stateTable
I0 = []
for i in list(omegaList[0]):
    I0 += [i[1].replace(".", "")]

for i in omegaList:
    for j in i:
        if "." in j[1][-1]:
            if j[1][-2] == "S":
                stateTable[omegaList.index(i)]["$"] = "Accept"
                break
            # Handle epsilon production or terminal reduction
            production_body = j[1].replace(".", "")
            if production_body in I0:
                for k in terms:
                    stateTable[omegaList.index(i)][k] = "r" + str(I0.index(production_body))
            else:
                # Special handling for epsilon or unmatched reductions
                for k in terms:
                    stateTable[omegaList.index(i)][k] = "r" + str(len(I0))  # Assign a unique rule index for epsilon

print("\nStateTable")

print(f'{" ": <9}', end="")
for i in new_row:
    print(f'|{i: <11}', end="")

print(f'\n{"-":-<66}')
for i in stateTable:
    print(f'{"I("+str(stateTable.index(i))+")": <9}', end="")
    for j in i:
        print(f'|{i[j]: <10}', end=" ")
    print()
