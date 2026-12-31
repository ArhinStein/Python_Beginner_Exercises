"""Practice creating, changing, looping through and nesting dictionaries."""


def show_key_value_pairs():
    """Read, add and remove values in a dictionary."""
    alien = {"color": "green", "points": 5}
    print(f"You just earned {alien['points']} points!")

    alien["speed"] = "slow"
    del alien["points"]
    print(alien)


def show_loops():
    """Loop through a dictionary's items, keys and values."""
    favorite_languages = {
        "jen": "Python",
        "sarah": "C",
        "edward": "Ruby",
        "phil": "Python",
    }
    for name, language in favorite_languages.items():
        print(f"{name.title()} likes {language}.")

    print("\nPeople who answered:")
    for name in favorite_languages:
        print(f"- {name.title()}")

    # A set removes duplicates, so Python is listed only once.
    print("\nLanguages mentioned:")
    for language in sorted(set(favorite_languages.values())):
        print(f"- {language}")


def show_nesting():
    """Combine dictionaries with lists and other dictionaries."""
    aliens = [
        {"color": "green", "points": 5},
        {"color": "yellow", "points": 10},
        {"color": "red", "points": 15},
    ]
    for alien in aliens:
        print(alien)

    pizza = {"crust": "thick", "toppings": ["mushrooms", "extra cheese"]}
    print(f"\nYou ordered a {pizza['crust']}-crust pizza with:")
    for topping in pizza["toppings"]:
        print(f"- {topping}")

    users = {
        "aeinstein": {
            "first": "albert",
            "last": "einstein",
            "location": "princeton",
        },
        "mcurie": {"first": "marie", "last": "curie", "location": "paris"},
    }
    for username, user in users.items():
        full_name = f"{user['first']} {user['last']}".title()
        print(f"\nUsername: {username}")
        print(f"\tFull name: {full_name}")
        print(f"\tLocation: {user['location'].title()}")


def main():
    """Run each group of dictionary examples."""
    show_key_value_pairs()
    print()
    show_loops()
    print()
    show_nesting()


if __name__ == "__main__":
    main()
