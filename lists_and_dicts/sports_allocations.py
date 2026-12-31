"""Look up the sport assigned to each person."""

SPORTS_ALLOCATIONS = {
    "Ralph Williams": "football",
    "Michael Tippett": "basketball",
    "Edward Elgar": "baseball",
    "Rebecca Clarke": "netball",
    "Ethel Smyth": "badminton",
    "Frank Bridge": "rugby",
}


def main():
    """Print each person's sport."""
    for name, sport in SPORTS_ALLOCATIONS.items():
        print(f"{name}: {sport}")


if __name__ == "__main__":
    main()
