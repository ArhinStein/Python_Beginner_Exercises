"""Practice while loops, including break and moving items between lists."""


def verify_users(unconfirmed_users):
    """Return the users in the order they were verified, last one first."""
    # Work on a copy so the caller's list isn't changed.
    remaining_users = list(unconfirmed_users)
    confirmed_users = []
    while remaining_users:
        confirmed_users.append(remaining_users.pop())
    return confirmed_users


def count_to(limit):
    """Print the numbers from 1 to limit."""
    current_number = 1
    while current_number <= limit:
        print(current_number)
        current_number += 1


def repeat_messages():
    """Repeat what the user types until they enter 'quit'."""
    while True:
        message = input("\nType a message, or 'quit' to stop: ")
        if message == "quit":
            break
        print(message)


def main():
    """Run each while loop example."""
    count_to(5)

    print("\nConfirmed users:")
    for user in verify_users(["alice", "brian", "candace"]):
        print(f"- {user.title()}")

    repeat_messages()


if __name__ == "__main__":
    main()
