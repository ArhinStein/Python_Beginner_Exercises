"""Practice creating, changing and slicing lists."""


def main():
    """Print examples of common list operations."""
    shopping_list = ["pen", "paper", "eraser", "ruler"]
    print(f"Original list: {shopping_list}")
    print(f"Third item: {shopping_list[2]}")

    shopping_list[3] = "long ruler"
    shopping_list.append("compass")
    shopping_list.insert(2, "protractor")
    print(f"After changes: {shopping_list}")

    shopping_list.sort()
    print(f"Sorted: {shopping_list}")

    del shopping_list[2]
    print(f"After deleting the third item: {shopping_list}")

    players = ["Charles", "Martin", "Michael", "Flavio", "Dinho"]
    print(f"\nFirst three players: {players[:3]}")
    print(f"From the third player on: {players[2:]}")

    print("Last three players:")
    for player in players[-3:]:
        print(f"- {player}")


if __name__ == "__main__":
    main()
