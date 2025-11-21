OPERATORS = set(['+', '-', '*', '/', '(', ')', '='])
PRI = {'+': 1, '-': 1, '*': 2, '/': 2, '=': 0}

print("\nSamrat Nakarmi")
print("Roll: 1230\n")

def infix_to_postfix(formula):
    stack = []
    output = ''
    for i, ch in enumerate(formula):
        if ch not in OPERATORS:
            output += ch
        elif ch == '(':
            stack.append(ch)
        elif ch == ')':
            while stack and stack[-1] != '(':
                output += stack.pop()
            stack.pop()
        elif ch == '-' and (i == 0 or formula[i - 1] in OPERATORS):  # Unary minus
            output += '0'  # Treat unary minus as 0 -
            stack.append(ch)
        else:
            while stack and stack[-1] != '(' and PRI[ch] <= PRI[stack[-1]]:
                output += stack.pop()
            stack.append(ch)
    while stack:
        output += stack.pop()
    print(f'POSTFIX: {output}')
    return output

def generate3AC(pos):
    print("### THREE ADDRESS CODE GENERATION ###")
    exp_stack = []
    t = 1

    for ch in pos:
        if ch not in OPERATORS:
            exp_stack.append(ch)
        elif ch == '=':
            var = exp_stack.pop()
            print(f'{var} := {exp_stack[-1]}')
        else:
            op2 = exp_stack.pop()
            op1 = exp_stack.pop()
            if ch == '-' and op1 == '0':  # Unary minus
                print(f't{t} := -{op2}')
            else:
                print(f't{t} := {op1} {ch} {op2}')
            exp_stack.append(f't{t}')
            t += 1

expres = input("INPUT THE EXPRESSION: ")
pos = infix_to_postfix(expres)
generate3AC(pos)