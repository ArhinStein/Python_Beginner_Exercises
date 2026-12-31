"""Practice if, elif and else statements."""

VOTING_AGE = 18


def can_vote(age):
    """Return True if someone of this age is old enough to vote."""
    return age >= VOTING_AGE


def get_admission_price(age):
    """Return the admission price in dollars for a visitor's age."""
    if age < 4:
        return 0
    if age < 18:
        return 5
    if age < 65:
        return 20
    return 10


def get_alien_points(color):
    """Return the points earned for shooting down an alien of this color."""
    if color == "green":
        return 5
    if color == "yellow":
        return 10
    return 15


def get_greeting(username):
    """Return a login greeting, with a special one for the admin."""
    if username == "admin":
        return "Hello admin, would you like to see a status report?"
    return f"Hello {username}, thank you for logging in again."


def is_username_taken(username, current_users):
    """Return True if the username exists, ignoring upper or lower case."""
    return username.lower() in [user.lower() for user in current_users]


def get_ordinal(number):
    """Return a whole number with its ordinal ending, such as 1st or 12th."""
    if number % 100 in (11, 12, 13):
        return f"{number}th"
    endings = {1: "st", 2: "nd", 3: "rd"}
    return f"{number}{endings.get(number % 10, 'th')}"


def main():
    """Print an example of each conditional."""
    print(f"Can a 17-year-old vote? {can_vote(17)}")

    for age in (3, 12, 40, 70):
        print(f"Admission at age {age}: ${get_admission_price(age)}")

    print(f"A green alien is worth {get_alien_points('green')} points.")

    for username in ("john", "emma", "admin"):
        print(get_greeting(username))

    current_users = ["john", "andrew", "peter", "paul", "emma"]
    for new_user in ("John", "sam"):
        if is_username_taken(new_user, current_users):
            print(f"{new_user} is taken. Please choose another username.")
        else:
            print(f"{new_user} is available.")

    print(", ".join(get_ordinal(number) for number in range(1, 10)))


if __name__ == "__main__":
    main()
