"""Practice reading and converting user input."""


def main():
    """Ask the user a few questions and respond to each answer."""
    message = input("Tell me something, and I will repeat it back to you: ")
    print(message)

    # Build a long prompt in a variable before passing it to input().
    prompt = "If you tell us who you are, we can personalize your messages."
    prompt += "\nWhat is your first name? "
    name = input(prompt)
    print(f"\nHello, {name.title()}!")

    # input() returns text, so convert it before doing arithmetic.
    age = int(input("How old are you? "))
    print(f"Next year you will be {age + 1}.")


if __name__ == "__main__":
    main()
