"""Loop through a dictionary of people and their favorite places."""

FAVORITE_PLACES = {
    "ewurama": "legon",
    "ogracious": "ashongman",
    "papa": "esiama",
}


def main():
    """Print each person's favorite place."""
    for name, place in FAVORITE_PLACES.items():
        print(f"{name.title()}'s favorite place is {place.title()}.")


if __name__ == "__main__":
    main()
