"""Practice creating a class and its instances."""


class Dog:
    """A simple model of a dog."""

    def __init__(self, name, age):
        """Store the dog's name and age."""
        self.name = name
        self.age = age

    def sit(self):
        """Return a message showing the dog sitting."""
        return f"{self.name.title()} is now sitting."

    def roll_over(self):
        """Return a message showing the dog rolling over."""
        return f"{self.name.title()} rolled over!"


def main():
    """Create a dog and give it commands."""
    dog = Dog("willie", 4)
    print(f"{dog.name.title()} is {dog.age} years old.")
    print(dog.sit())
    print(dog.roll_over())


if __name__ == "__main__":
    main()
