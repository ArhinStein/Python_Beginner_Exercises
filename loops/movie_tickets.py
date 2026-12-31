"""Calculate movie ticket prices until the user quits."""


def get_ticket_price(age):
    """Return the ticket price in dollars for a customer's age."""
    if age < 3:
        return 0
    if age <= 12:
        return 10
    return 15


def main():
    """Ask for ages and print the price for each one."""
    while True:
        answer = input("\nEnter your age, or 'quit' to stop: ")
        if answer == "quit":
            break
        try:
            price = get_ticket_price(int(answer))
        except ValueError:
            print("Please enter your age as a whole number.")
        else:
            print("Your ticket is free!" if price == 0 else f"${price}")


if __name__ == "__main__":
    main()
