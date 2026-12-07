def calculate(a, b, operator):
    if operator == '+':
        return a + b
    elif operator == '-':
        return a - b
    elif operator == '*':
        return a * b
    elif operator == '/':
        if b == 0:
            return "Error"
        return a / b
    elif operator == '**':
        return a ** b
    else:
        return "Invalid operator"

first_number = int(input("Enter the first number:"))
operator = input("Enter the operator (+, -, *, /, **):")
second_number = int(input("Enter the second number:"))
print("Result:", calculate(first_number, second_number, operator))