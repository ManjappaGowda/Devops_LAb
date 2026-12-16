def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


a = float(input("Enter first num: "))
b = float(input("Enter second num: "))

print("Result:", divide(a, b))