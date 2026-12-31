"""Collect pizza toppings until the user quits."""


def main():
    """Ask for toppings and confirm each one."""
    while True:
        topping = input("\nEnter a pizza topping, or 'quit' to stop: ")
        if topping == "quit":
            break
        print(f"I'll add {topping} to your pizza.")


if __name__ == "__main__":
    main()
