"""Store facts about countries in a nested dictionary."""

COUNTRIES = {
    "ghana": {"capital": "accra", "known_for": "gold and cocoa"},
    "ivory coast": {
        "capital": "yamoussoukro",
        "known_for": "cocoa and coffee",
    },
    "senegal": {"capital": "dakar", "known_for": "mbalax music"},
}


def describe_country(name, facts):
    """Return a sentence about a country."""
    return (
        f"The capital of {name.title()} is {facts['capital'].title()}. "
        f"The country is known for {facts['known_for']}."
    )


def main():
    """Print a sentence about each country."""
    for name, facts in COUNTRIES.items():
        print(describe_country(name, facts))


if __name__ == "__main__":
    main()
