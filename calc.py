
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b

def square(a):
    return a * a


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


a = float(input("Enter first num: "))
b = float(input("Enter second num: "))

print("Addition:", add(a, b))
print("Subtraction:", subtract(a, b))
print("Multiplication:", multiply(a, b))

