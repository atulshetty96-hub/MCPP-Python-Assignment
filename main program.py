"""
Menu-driven application demonstrating functions from the custom mymath module.
"""

import mymath


def read_integer(prompt: str) -> int:
    """Keep asking until the user enters a valid integer."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def main() -> None:
    """Run the mathematical operations menu."""
    while True:
        print("\n===== MATHEMATICAL OPERATIONS =====")
        print("1. Find factorial")
        print("2. Check prime number")
        print("3. Reverse a number")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "4":
            print("Program ended. Thank you!")
            break

        if choice not in {"1", "2", "3"}:
            print("Invalid choice. Please select 1, 2, 3 or 4.")
            continue

        number = read_integer("Enter an integer: ")

        if choice == "1":
            answer = mymath.factorial(number)
            if answer is None:
                print("Factorial is not defined for negative integers.")
            else:
                print(f"Factorial of {number} = {answer}")

        elif choice == "2":
            if mymath.is_prime(number):
                print(f"{number} is a prime number.")
            else:
                print(f"{number} is not a prime number.")

        else:
            print(f"Reverse of {number} = {mymath.reverse_number(number)}")


if __name__ == "__main__":
    main()
