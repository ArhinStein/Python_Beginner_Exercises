"""Poll users about the mountain they would like to climb."""


def main():
    """Collect responses in a dictionary, then print the results."""
    responses = {}
    while True:
        name = input("\nWhat is your name? ")
        responses[name] = input("Which mountain would you like to climb? ")

        repeat = input("Would anyone else like to respond? (yes/no) ")
        if repeat.strip().lower() != "yes":
            break

    print("\n--- Poll Results ---")
    for name, mountain in responses.items():
        print(f"{name.title()} would like to climb {mountain.title()}.")


if __name__ == "__main__":
    main()
