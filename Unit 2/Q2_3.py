# Name: Priya Jain
# Roll Number: 11030
# Unit: 2
# Question Number: 2.3
# Program: Fault-Tolerant Scientific Calculator & Logger

import math

# Custom Exception
class NegativeSqrtError(Exception):
    pass


# Store calculation history
history = []


def calculator():

    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. View History")
    print("12. Exit")

    try:

        choice = int(input("Enter your choice: "))

        if choice == 11:

            print("\n===== CALCULATION HISTORY =====")

            if not history:
                print("No calculations available.")
            else:
                for item in history:
                    print(item)

            return

        if choice == 12:
            print("Exiting Calculator...")
            return False

        result = None

        if choice in [1, 2, 3, 4, 5]:

            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                result = a + b
                operation = "Addition"

            elif choice == 2:
                result = a - b
                operation = "Subtraction"

            elif choice == 3:
                result = a * b
                operation = "Multiplication"

            elif choice == 4:
                result = a / b
                operation = "Division"

            elif choice == 5:
                result = math.pow(a, b)
                operation = "Power"

        elif choice in [6, 7, 8, 9, 10]:

            a = float(input("Enter a number: "))

            if choice == 6:

                if a < 0:
                    raise NegativeSqrtError(
                        "Square root of negative number is not allowed."
                    )

                result = math.sqrt(a)
                operation = "Square Root"

            elif choice == 7:

                result = math.log(a)
                operation = "Natural Logarithm"

            elif choice == 8:

                result = math.sin(math.radians(a))
                operation = "Sine"

            elif choice == 9:

                result = math.cos(math.radians(a))
                operation = "Cosine"

            elif choice == 10:

                if a % 180 == 90:
                    raise ValueError("Tangent is undefined at this angle.")

                result = math.tan(math.radians(a))
                operation = "Tangent"

        else:
            print("Invalid choice!")
            return

    except ValueError as e:

        print("Value Error:", e)

    except ZeroDivisionError:

        print("Error: Cannot divide by zero.")

    except OverflowError:

        print("Error: Number is too large.")

    except NegativeSqrtError as e:

        print("Custom Error:", e)

    except Exception as e:

        print("Unexpected Error:", e)

    else:

        print("Operation:", operation)
        print("Result:", result)

        history.append(
            operation + " = " + str(result)
        )

    finally:

        print("Calculator execution completed.")
        print("Audit Status: Checked.")


# Main program
while True:

    status = calculator()

    if status is False:
        break