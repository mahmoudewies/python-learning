#=================================================================
# PROJECT: Calculator
# CATEGORY: Python Fundamentals
#=================================================================
# LEARNING FOCUS:
# [01] Functions          -> Create Reusable Operations
# [02] Parameters         -> Pass Values to Functions
# [03] Return Statements  -> Return Calculation Results

#=================================================================
logo = r"""
 _____________________
|  _________________  |
| | Pythonista   0. | |  .----------------.  .----------------.  .----------------.  .----------------. 
| |_________________| | | .--------------. || .--------------. || .--------------. || .--------------. |
|  ___ ___ ___   ___  | | |     ______   | || |      __      | || |   _____      | || |     ______   | |
| | 7 | 8 | 9 | | + | | | |   .' ___  |  | || |     /  \     | || |  |_   _|     | || |   .' ___  |  | |
| |___|___|___| |___| | | |  / .'   \_|  | || |    / /\ \    | || |    | |       | || |  / .'   \_|  | |
| | 4 | 5 | 6 | | - | | | |  | |         | || |   / ____ \   | || |    | |   _   | || |  | |         | |
| |___|___|___| |___| | | |  \ `.___.'\  | || | _/ /    \ \_ | || |   _| |__/ |  | || |  \ `.___.'\  | |
| | 1 | 2 | 3 | | x | | | |   `._____.'  | || ||____|  |____|| || |  |________|  | || |   `._____.'  | |
| |___|___|___| |___| | | |              | || |              | || |              | || |              | |
| | . | 0 | = | | / | | | '--------------' || '--------------' || '--------------' || '--------------' |
| |___|___|___| |___| |  '----------------'  '----------------'  '----------------'  '----------------' 
|_____________________|
"""
print(logo)

#------------------------- MATHEMATICAL OPERATIONS ----------------

def add(n1, n2):
    """Add two numbers."""
    return n1 + n2


def subtract(n1, n2):
    """Subtract the second number from the first."""
    return n1 - n2


def multiply(n1, n2):
    """Multiply two numbers."""
    return n1 * n2


def divide(n1, n2):
    """Divide the first number by the second."""
    return n1 / n2


#------------------------- INITIALIZATION -------------------------
result = 0
should_continue = "y"

#------------------------- CALCULATOR -----------------------------
should_continue = "y"
while should_continue=='y' or should_continue=='n':

    number1 = float(input("What's your first number?\n"))
    should_continue = "y"
    while should_continue == "y":

        print("+\n-\n*\n/\n")

        operation = input("Pick an operation: ")
        number2 = float(input("What's your next number?\n"))

        #--------------------- PERFORM CALCULATION ----------------

        if operation == "+":
            result = add(number1, number2)

        elif operation == "-":
            result = subtract(number1, number2)

        elif operation == "*":
            result = multiply(number1, number2)

        elif operation == "/":
            if number2 == 0:
                print("YOU CANNOT DIVIDE BY ZERO!")
                break
            result = divide(number1, number2)

        else:
            print("Invalid operation!")
            continue

        #--------------------- DISPLAY RESULT ---------------------

        print(f"{number1} {operation} {number2} = {result}")

        #--------------------- CONTINUE OR RESTART ----------------

        should_continue = input(
            f"Type 'y' to continue with {result}, "
            "or 'n' to start a new calculation: "
        ).lower()

        number1 = result

    print("\nStarting a new calculation...\n")

