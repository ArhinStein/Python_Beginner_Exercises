"""Practice arithmetic operators and the math module."""

import math


def main():
    """Print the results of common arithmetic operations."""
    print(f"2 squared: {2**2}")
    print(f"9 divided by 2: {9 / 2}")
    print(f"9 divided by 2, whole part only: {9 // 2}")
    print(f"Remainder of 9 divided by 2: {9 % 2}")
    print(f"3 to the power of 4: {pow(3, 4)}")
    print(f"Absolute value of -10: {abs(-10)}")

    # Python rounds halves to the nearest even number, so 2.5 becomes 2.
    print(f"2.5 rounded: {round(2.5)}")
    print(f"3.26 rounded down: {math.floor(3.26)}")
    print(f"3.26 rounded up: {math.ceil(3.26)}")
    print(f"Square root of 84: {math.sqrt(84):.2f}")


if __name__ == "__main__":
    main()
