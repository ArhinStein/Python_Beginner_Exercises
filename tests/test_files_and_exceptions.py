"""Tests for the scripts in files_and_exceptions."""

from files_and_exceptions import division_calculator
from files_and_exceptions.pi_digits_reader import PI_DIGITS_FILE, read_pi
from files_and_exceptions.word_replacer import replace_word


def test_read_pi():
    assert read_pi(PI_DIGITS_FILE) == "3.141592653589793238462643383279"


def test_replace_word_leaves_the_file_unchanged(tmp_path):
    path = tmp_path / "notes.txt"
    path.write_text("I like Python.", encoding="utf-8")
    assert replace_word(path, "Python", "Dart") == "I like Dart."
    assert path.read_text(encoding="utf-8") == "I like Python."


def test_calculator_handles_errors_and_saves_answers(
    tmp_path, monkeypatch, capsys
):
    results_file = tmp_path / "results.txt"
    replies = iter(["10", "4", "1", "0", "two", "1", "q"])
    monkeypatch.setattr(division_calculator, "RESULTS_FILE", results_file)
    monkeypatch.setattr("builtins.input", lambda _prompt: next(replies))

    division_calculator.main()

    output = capsys.readouterr().out
    assert "can't divide by zero" in output
    assert "numbers only" in output
    assert results_file.read_text(encoding="utf-8") == "2.5\n"
