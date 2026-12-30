from random import randint

class Die():
    def __init__(self, sides):
        self.sides = sides

    def roll_dice(self, times):
        for roll in range(times):
            x = randint(1, self.sides)
            print(x)
outcome = Die(6)
outcome.roll_dice(10)