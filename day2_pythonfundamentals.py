#Simple calculator
n1 = int(input("Enter n1: "))
n2 = int(input("Enter n2: "))
op = input("Enter operator (+ - * /): ")

if op == '+':
    print(n1+n2)
elif op == '-':
    print(n1-n2)
elif op == '*':
    print(n1*n2)
elif op == '/':
    print(n1/n2)
else:
    print("Invalid operator")

