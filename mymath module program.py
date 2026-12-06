"""Reusable mathematical functions for the main.py program."""

def factorial(n: int):
    """Return n factorial.
    Return None for negative input because factorial is not defined there."""
    if n < 0:
        return None

    result = 1
    for number in range(1, n + 1):
        result *= number
    return result


def is_prime(n: int) -> bool:
    """Return True if n is prime; otherwise return False."""
    if n <= 1:
        return False

    # Checking divisors only up to the square root is sufficient.
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1
    return True


def reverse_number(n: int) -> int:
    """Return the digits of an integer in reverse order, preserving its sign."""
    sign = -1 if n < 0 else 1
    number = abs(n)
    reversed_number = 0

    while number > 0:
        digit = number % 10
        reversed_number = reversed_number * 10 + digit
        number //= 10

    return sign * reversed_number
