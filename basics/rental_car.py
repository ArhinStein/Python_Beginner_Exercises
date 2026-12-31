"""Check whether a requested rental car is available."""

AVAILABLE_CARS = ("subaru", "toyota")


def is_available(car):
    """Return True if the car is available, ignoring upper or lower case."""
    return car.strip().lower() in AVAILABLE_CARS


def main():
    """Ask which car the user wants and check for it."""
    car = input("What kind of car would you like? ")
    if is_available(car):
        print(f"\nLet me see if I can find you a {car.title()}!")
    else:
        print(f"\nSorry, we don't have a {car.title()}.")


if __name__ == "__main__":
    main()
