"""Practice for loops, ranges, list comprehensions and statistics."""

import statistics


def main():
    """Print examples of for loops and number lists."""
    for magician in ("Alice", "David", "Caroline"):
        print(f"{magician}, that was a great trick!")

    print(f"\nNumbers: {list(range(9))}")
    print(f"Even numbers: {list(range(2, 11, 2))}")
    print(f"Odd numbers: {list(range(1, 20, 2))}")

    # Build a list with a loop, then do the same with a comprehension.
    squares = []
    for number in range(9):
        squares.append(number**2)  # noqa: PERF401
    print(f"\nSquares: {squares}")

    cubes = [number**3 for number in range(9)]
    print(f"Cubes: {cubes}")

    print(f"\nSmallest square: {min(squares)}")
    print(f"Largest square: {max(squares)}")
    print(f"Sum of squares: {sum(squares)}")
    print(f"Mean of squares: {statistics.mean(squares):.2f}")
    print(f"Median of squares: {statistics.median(squares)}")


if __name__ == "__main__":
    main()
