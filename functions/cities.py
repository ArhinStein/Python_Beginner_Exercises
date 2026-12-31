"""Practice default argument values."""


def describe_city(city, country="ghana"):
    """Return a sentence saying which country a city is in."""
    return f"{city.title()} is in {country.title()}."


def main():
    """Describe several cities, using the default country where possible."""
    print(describe_city("accra"))
    print(describe_city("cape coast"))
    print(describe_city("dakar", country="senegal"))


if __name__ == "__main__":
    main()
