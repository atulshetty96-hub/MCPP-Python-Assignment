"""
Menu-driven calculator supporting addition, subtraction, multiplication and division.
"""

def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of two numbers."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def divide(a: float, b: float):
    """Return the quotient, or None when the divisor is zero."""
    if b == 0:
        return None
    return a / b


def read_number(prompt: str) -> float:
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def main() -> None:
    """Display the calculator menu and process the user's choice."""
    operations = {
        "1": ("Addition", add),
        "2": ("Subtraction", subtract),
        "3": ("Multiplication", multiply),
        "4": ("Division", divide),
    }

    while True:
        print("\\n===== PYTHON CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "5":
            print("Thank you for using the calculator.")
            break

        if choice not in operations:
            print("Invalid choice. Select an option from 1 to 5.")
            continue

        first = read_number("Enter the first number: ")
        second = read_number("Enter the second number: ")
        operation_name, operation = operations[choice]
        result = operation(first, second)

        if result is None:
            print("Error: Division by zero is not allowed.")
        else:
            print(f"{operation_name} result: {result:g}")


if __name__ == "__main__":
    main()
