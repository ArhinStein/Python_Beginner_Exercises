"""Divide numbers, handle errors and save the answers to a file."""

from pathlib import Path

RESULTS_FILE = Path(__file__).parent / "division_results.txt"


def save_answers(answers, path):
    """Write each answer on its own line, replacing any earlier results."""
    path.write_text(
        "".join(f"{answer}\n" for answer in answers), encoding="utf-8"
    )


def main():
    """Divide pairs of numbers until the user quits, then save the answers."""
    print("Give me two numbers, and I'll divide them. Enter 'q' to quit.")
    answers = []
    while True:
        first_number = input("\nFirst number: ")
        if first_number == "q":
            break
        second_number = input("Second number: ")
        if second_number == "q":
            break

        try:
            answer = float(first_number) / float(second_number)
        except ZeroDivisionError:
            print("You can't divide by zero.")
        except ValueError:
            print("Please enter numbers only.")
        else:
            print(answer)
            answers.append(answer)

    if answers:
        save_answers(answers, RESULTS_FILE)
        print(f"\nSaved {len(answers)} answer(s) to {RESULTS_FILE.name}.")


if __name__ == "__main__":
    main()
