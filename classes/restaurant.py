"""Model a restaurant and a more specific kind of restaurant."""


class Restaurant:
    """A simple model of a restaurant."""

    def __init__(self, name, cuisine_type):
        """Store the restaurant's name and cuisine."""
        self.name = name
        self.cuisine_type = cuisine_type

    def describe(self):
        """Return a sentence describing the restaurant."""
        return f"{self.name.title()} serves {self.cuisine_type.title()} food."


class IceCreamStand(Restaurant):
    """A restaurant that sells ice cream flavors."""

    def __init__(self, name, flavors=()):
        """Set up the stand with its starting flavors."""
        super().__init__(name, cuisine_type="ice cream")
        self.flavors = list(flavors)

    def add_flavor(self, flavor):
        """Add a flavor unless the stand already has it."""
        if flavor not in self.flavors:
            self.flavors.append(flavor)

    def describe(self):
        """Return a sentence listing the available flavors."""
        if not self.flavors:
            return f"{self.name.title()} has no flavors yet."
        return f"{self.name.title()} sells {', '.join(self.flavors)}."


def main():
    """Create two restaurants and an ice cream stand."""
    print(Restaurant("protea", "french").describe())
    print(Restaurant("star", "italian").describe())

    stand = IceCreamStand("ahenfie", ["chocolate", "banana"])
    stand.add_flavor("apple")
    print(stand.describe())


if __name__ == "__main__":
    main()
