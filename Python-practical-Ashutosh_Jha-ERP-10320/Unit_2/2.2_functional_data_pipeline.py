# Name: Ashutosh Jha
# Roll Number: ERP-10320
# Unit: 2
# Question: 2.2

operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(message="Welcome"):
    global operations
    operations += 1
    print(message)

def show_details(name, course="Python"):
    global operations
    operations += 1
    print("Name:", name, "| Course:", course)

def square_and_discount(number):
    return number ** 2 * 0.90

while True:
    print("\n1 Fibonacci  2 Factorial  3 Recursive list sum")
    print("4 Binary search  5 Function arguments/scope  6 Data pipeline  0 Exit")
    choice = input("Choose: ")

    if choice == "1":
        n = int(input("Enter n (0 to 20): "))
        if 0 <= n <= 20:
            print([fibonacci(i) for i in range(n)])
        else:
            print("Enter a value from 0 to 20.")
    elif choice == "2":
        n = int(input("Enter a non-negative number: "))
        if 0 <= n <= 900:
            print("Factorial:", factorial(n))
        else:
            print("Invalid range.")
    elif choice == "3":
        values = list(map(int, input("Enter numbers separated by spaces: ").split()))
        print("Recursive sum:", recursive_sum(values))
    elif choice == "4":
        values = sorted(map(int, input("Enter sorted numbers: ").split()))
        target = int(input("Target: "))
        print("Index:", binary_search(values, target))
    elif choice == "5":
        greet()
        greet("Hello from a function")
        show_details(name="Anjney")
        print("Global operation count:", operations)
    elif choice == "6":
        values = list(map(float, input("Enter numbers separated by spaces: ").split()))
        cleaned = list(filter(lambda x: x >= 0, values))
        evens = list(filter(lambda x: x % 2 == 0, cleaned))
        transformed = list(map(square_and_discount, cleaned))
        print("Without negatives:", cleaned)
        print("Even values:", evens)
        print("Squared values after 10% discount:", transformed)
    elif choice == "0":
        break
    else:
        print("Invalid choice.")
