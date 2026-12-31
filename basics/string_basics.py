"""Practice string methods, escape characters and formatting."""


def main():
    """Print examples of common string operations."""
    name = "ada lovelace"
    print(f"Hello, {name.title()}!")
    print(f"Upper case: {name.upper()}")

    print("Tabs:\tPython\tC\tJava")
    print("New lines:\nPython\nC\nJava")
    print("Both:\n\tPython\n\tC\n\tJava")

    multi_line_text = """This is a string
that covers two lines."""
    print(multi_line_text)

    # Three ways to insert values. F-strings are the modern choice.
    score = 1000
    print("I scored %s points" % score)  # noqa: UP031
    print("I scored {} points".format(score))  # noqa: UP032
    print(f"I scored {score} points")

    heading = "Kwame Nkrumah University of Science and Technology"
    print(heading.center(70))
    print("College of Engineering".center(70))
    print("Kumasi".center(70))


if __name__ == "__main__":
    main()
