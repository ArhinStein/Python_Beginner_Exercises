"""Loop through a list of dictionaries about pets and their owners."""

PETS = [
    {"name": "biggy", "animal": "dog", "owner": "ogracious"},
    {"name": "climy", "animal": "monkey", "owner": "ewurama"},
    {"name": "quii", "animal": "pig", "owner": "papa"},
    {"name": "whiskers", "animal": "cat", "owner": "stein"},
]


def describe_pet(pet):
    """Return a sentence about a pet and its owner."""
    return (
        f"{pet['owner'].title()} has a {pet['animal']} "
        f"named {pet['name'].title()}."
    )


def main():
    """Print a sentence about each pet."""
    for pet in PETS:
        print(describe_pet(pet))


if __name__ == "__main__":
    main()
