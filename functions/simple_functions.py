"""Practice defining and calling simple functions."""


def display_message():
    """Print a message about this chapter."""
    print("I'm learning about functions in this chapter.")


def favorite_book(title):
    """Print a sentence about a favorite book."""
    print(f"One of my favorite books is {title}.")


def main():
    """Call each function."""
    display_message()
    favorite_book("Alice in Wonderland")


if __name__ == "__main__":
    main()
