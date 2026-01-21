# Simple Calculator System (SCS)

def add(number1, number2):
    return number1 + number2

def subtract(number1, number2):
    return number1 - number2

def multiply(number1, number2):
    return number1 * number2

def divide(number1, number2):
    if number2 == 0:
        return "Cannot divide by zero"
    return number1 / number2


print("Simple Calculator System")

# Fixed numbers (no user input)
number1 = 10
number2 = 7

print("First Number:", number1)
print("Second Number:", number2)

print("Addition Result:", add(number1, number2))
print("Subtraction Result:", subtract(number1, number2))
print("Multiplication Result:", multiply(number1, number2))
print("Division Result:", divide(number1, number2))
