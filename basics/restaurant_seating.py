"""Decide whether a dinner group has to wait for a table."""

MAX_GROUP_SIZE = 8


def needs_to_wait(group_size):
    """Return True if the group is too large to be seated right away."""
    return group_size > MAX_GROUP_SIZE


def main():
    """Ask for the group size and report whether a table is ready."""
    group_size = int(input("How many people are in your dinner group? "))
    if needs_to_wait(group_size):
        print("\nYou will have to wait for a table.")
    else:
        print("\nYour table is ready!")


if __name__ == "__main__":
    main()
