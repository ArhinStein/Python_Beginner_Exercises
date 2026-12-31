"""Practice reading a file and replacing words in its text."""

from pathlib import Path

NOTES_FILE = Path(__file__).parent / "data" / "learn_python.txt"


def replace_word(path, old_word, new_word):
    """Return a file's text with one word replaced by another."""
    return path.read_text(encoding="utf-8").replace(old_word, new_word)


def main():
    """Print the notes, then print them again about a different language."""
    print(NOTES_FILE.read_text(encoding="utf-8"))
    print(replace_word(NOTES_FILE, "Python", "Dart"))


if __name__ == "__main__":
    main()
