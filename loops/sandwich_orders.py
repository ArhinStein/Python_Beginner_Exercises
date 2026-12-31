"""Process a list of sandwich orders, skipping any that are sold out."""


def make_sandwiches(orders, sold_out=()):
    """Return the finished sandwiches in the order they were requested."""
    return [order for order in orders if order not in sold_out]


def main():
    """Make every sandwich that is still available."""
    orders = ["pastrami", "tuna", "pastrami", "pepperoni", "cheese"]

    print("Sorry, the deli has run out of pastrami.")
    print("\nSandwiches made today:")
    for sandwich in make_sandwiches(orders, sold_out=("pastrami",)):
        print(f"- {sandwich.title()}")


if __name__ == "__main__":
    main()
