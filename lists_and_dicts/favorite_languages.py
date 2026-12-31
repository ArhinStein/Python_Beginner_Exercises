"""Count votes for favorite programming languages."""

from collections import Counter

FAVORITE_LANGUAGES = {
    "jen": "Python",
    "sarah": "C",
    "edward": "Ruby",
    "phil": "Python",
}


def count_votes(favorite_languages):
    """Return how many people chose each language."""
    return Counter(favorite_languages.values())


def main():
    """Print each person's choice, then the totals."""
    for name, language in FAVORITE_LANGUAGES.items():
        print(f"{name.title()}'s favorite language is {language}.")

    print("\nVotes:")
    for language, votes in count_votes(FAVORITE_LANGUAGES).most_common():
        print(f"- {language}: {votes}")


if __name__ == "__main__":
    main()
