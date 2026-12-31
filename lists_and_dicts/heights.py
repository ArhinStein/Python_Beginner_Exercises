"""Loop through a list of dictionaries and find the largest value."""

PEOPLE = [
    {"name": "papa", "height_cm": 180},
    {"name": "ewurama", "height_cm": 165},
    {"name": "ogracious", "height_cm": 172},
]


def get_tallest(people):
    """Return the person with the greatest height."""
    return max(people, key=lambda person: person["height_cm"])


def main():
    """Print each person's height, then the tallest person."""
    for person in PEOPLE:
        print(f"{person['name'].title()} is {person['height_cm']} cm tall.")
    print(f"{get_tallest(PEOPLE)['name'].title()} is the tallest.")


if __name__ == "__main__":
    main()
