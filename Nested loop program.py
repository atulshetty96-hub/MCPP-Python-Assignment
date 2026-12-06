"""
Print multiplication tables from 1 to 10 using nested for loops.
"""

def main() -> None:
    """Display a formatted 10 by 10 multiplication table."""
    print("MULTIPLICATION TABLE GRID (1 TO 10)")
    print("-" * 49)

    # Outer loop selects the row; inner loop calculates each product.
    for row in range(1, 11):
        for column in range(1, 11):
            print(f"{row * column:4}", end="")
        print()


if __name__ == "__main__":
    main()
