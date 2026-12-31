"""Practice optional arguments and calling a function in a loop."""


def get_formatted_name(first_name, last_name, middle_name=""):
    """Return a full name with each part capitalized."""
    name_parts = [first_name, middle_name, last_name]
    return " ".join(part for part in name_parts if part).title()


def main():
    """Greet users by name until someone enters 'q'."""
    print("Enter 'q' at any time to quit.")
    while True:
        first_name = input("\nFirst name: ")
        if first_name == "q":
            break
        middle_name = input("Middle name (press Enter to skip): ")
        if middle_name == "q":
            break
        last_name = input("Last name: ")
        if last_name == "q":
            break

        full_name = get_formatted_name(first_name, last_name, middle_name)
        print(f"Hello, {full_name}!")


if __name__ == "__main__":
    main()
