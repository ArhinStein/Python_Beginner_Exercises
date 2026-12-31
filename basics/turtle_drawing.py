"""Draw a square with the turtle module. This opens a window."""

import turtle


def draw_square(pen, side_length):
    """Draw a square with sides of the given length."""
    for _ in range(4):
        pen.forward(side_length)
        pen.left(90)


def main():
    """Open a window and draw a square."""
    draw_square(turtle.Turtle(), 90)
    turtle.done()


if __name__ == "__main__":
    main()
