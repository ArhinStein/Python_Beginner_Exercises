"""Practice positional, keyword and default arguments."""


def describe_shirt(message="I love Python", size="large"):
    """Return a sentence describing a shirt order."""
    return f"This {size} shirt says: {message}"


def main():
    """Describe shirts using each style of argument."""
    print(describe_shirt())
    print(describe_shirt("Hello, world", "medium"))
    print(describe_shirt(size="small", message="Keep learning"))


if __name__ == "__main__":
    main()
