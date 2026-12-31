"""Practice the modulo operator by checking number properties."""


def is_even(number):
    """Return True if number is even."""
    return number % 2 == 0


def is_multiple_of(number, factor):
    """Return True if number is a multiple of factor."""
    return number % factor == 0


def main():
    """Ask for a number and describe it."""
    number = int(input("Enter a whole number: "))
    parity = "even" if is_even(number) else "odd"
    print(f"\n{number} is {parity}.")

    if is_multiple_of(number, 10):
        print(f"{number} is a multiple of 10.")
    else:
        print(f"{number} is not a multiple of 10.")


if __name__ == "__main__":
    main()
