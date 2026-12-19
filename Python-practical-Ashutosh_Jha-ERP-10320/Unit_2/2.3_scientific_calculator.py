# Name: Ashutosh Jha
# Roll Number: ERP-10320
# Unit: 2
# Question: 2.3

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(operation, a, b=None):
    if operation == "add":
        return a + b
    if operation == "subtract":
        return a - b
    if operation == "multiply":
        return a * b
    if operation == "divide":
        return a / b
    if operation == "power":
        return a ** b
    if operation == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot calculate square root of a negative number.")
        return math.sqrt(a)
    if operation == "log":
        return math.log(a)
    if operation == "sin":
        return math.sin(math.radians(a))
    if operation == "cos":
        return math.cos(math.radians(a))
    raise ValueError("Unknown operation.")

while True:
    print("\nOperations: add, subtract, multiply, divide, power, sqrt, log, sin, cos, exit")
    op = input("Choose operation: ").lower().strip()
    if op == "exit":
        break
    try:
        a = float(input("Enter first number: "))
        if op in ("add", "subtract", "multiply", "divide", "power"):
            b = float(input("Enter second number: "))
            result = calculate(op, a, b)
        else:
            result = calculate(op, a)
    except ValueError as error:
        print("Input/operation error:", error)
    except ZeroDivisionError:
        print("Error: division by zero is not allowed.")
    except OverflowError:
        print("Error: result is too large.")
    except NegativeSqrtError as error:
        print("Calculation error:", error)
    else:
        print("Result:", result)
        history.append((op, a, result))
    finally:
        print("Audit: calculator operation attempt completed.")

print("\nValid calculation history:")
for item in history:
    print(item)
