def cal(a, b, op):
    if op == '*':
        return a * b
    elif op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '/':
        if b != 0:
            return a / b
        else:
            return "Invalid da"
    else:
        return "Not valid, try again"


a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
op = input("Enter the operator (+, -, *, /): ")
res = cal(a, b, op)
print("Result:", res)
