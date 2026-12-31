"""Model a die and roll it with the random module."""

from random import randint


class Die:
    """A die with any number of sides."""

    def __init__(self, sides=6):
        """Store the number of sides."""
        self.sides = sides

    def roll(self):
        """Return a random number from 1 to the number of sides."""
        return randint(1, self.sides)


def main():
    """Roll three different dice ten times each."""
    for sides in (6, 10, 20):
        die = Die(sides)
        print(f"{sides}-sided die: {[die.roll() for _ in range(10)]}")


if __name__ == "__main__":
    main()
