# Name: Priya Jain
# Roll Number: 11030
# Unit: 2
# Question Number: 2.2
# Program: Functional Data Pipeline & Recursive Toolkit

operations = 0


# Fibonacci using recursion
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Factorial using recursion
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Recursive list sum
def recursive_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + recursive_sum(lst[1:])


# Recursive binary search
def binary_search(arr, key, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1)
    else:
        return binary_search(arr, key, mid + 1, high)


# Default argument
def greet(name="Student"):
    print("Welcome", name)


# Keyword arguments
def student_info(name, course):
    print("Name:", name)
    print("Course:", course)


# Global variable example
def count_operation():
    global operations
    operations += 1


# Data transformation pipeline
def data_pipeline():
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    # Remove negative numbers
    clean = list(filter(lambda x: x >= 0, numbers))

    # Extract even numbers
    evens = list(filter(lambda x: x % 2 == 0, clean))

    # Calculate discounted values (10% discount)
    discounted = list(map(lambda x: x * 0.9, evens))

    # Calculate squares
    squared = list(map(lambda x: x ** 2, evens))

    print("Original List:", numbers)
    print("Clean List:", clean)
    print("Even Numbers:", evens)
    print("Discounted Values:", discounted)
    print("Squared Values:", squared)


# Main menu
while True:

    print("\n===== RECURSIVE TOOLKIT =====")
    print("1. Fibonacci Series")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Data Transformation Pipeline")
    print("7. Show Total Operations")
    print("8. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:

            n = int(input("Enter number of terms: "))

            if n < 0:
                print("Enter a non-negative number.")
                continue

            print("Fibonacci Series:")

            for i in range(n):
                print(fibonacci(i), end=" ")

            print()
            count_operation()

        elif choice == 2:

            n = int(input("Enter a number: "))

            if n < 0:
                print("Factorial is not defined for negative integers.")
                continue

            print("Factorial:", factorial(n))
            count_operation()

        elif choice == 3:

            lst = list(map(int, input("Enter numbers: ").split()))

            print("List Sum:", recursive_sum(lst))
            count_operation()

        elif choice == 4:

            arr = list(map(int, input("Enter sorted numbers: ").split()))

            if arr != sorted(arr):
                print("Please enter a sorted list.")
                continue

            key = int(input("Enter element to search: "))

            result = binary_search(arr, key, 0, len(arr) - 1)

            if result == -1:
                print("Element not found.")
            else:
                print("Element found at index:", result)

            count_operation()

        elif choice == 5:

            greet()
            greet("Priya Jain")

            student_info(course="Python", name="Priya Jain")

            count_operation()

        elif choice == 6:

            data_pipeline()
            count_operation()

        elif choice == 7:

            print("Total Operations Executed:", operations)

        elif choice == 8:

            print("Exiting Program...")
            break

        else:
            print("Invalid choice! Try again.")

    except ValueError:
        print("Please enter valid numeric input.")