"""Practice reading a text file line by line."""

from pathlib import Path

PI_DIGITS_FILE = Path(__file__).parent / "data" / "pi_digits.txt"


def read_pi(path):
    """Return the digits of pi in a file as a single string."""
    with path.open(encoding="utf-8") as file:
        return "".join(line.strip() for line in file)


def main():
    """Print pi and the number of decimal places in the file."""
    pi = read_pi(PI_DIGITS_FILE)
    decimal_places = len(pi) - len("3.")
    print(pi)
    print(f"Decimal places: {decimal_places}")


if __name__ == "__main__":
    main()
