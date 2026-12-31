# Python Beginner Exercises

[![Checks](https://github.com/ArhinStein/Python_Beginner_Exercises/actions/workflows/checks.yml/badge.svg)](https://github.com/ArhinStein/Python_Beginner_Exercises/actions/workflows/checks.yml)

Practice scripts covering core Python, from strings and loops to classes, files and error handling. I first wrote them in 2020 while working through *Python Crash Course* by Eric Matthes. In December 2026 they were refactored with AI assistance to follow PEP 8 and to add automated tests.

## What's covered

| Folder | Topics | Start with |
| --- | --- | --- |
| [`basics`](basics) | Strings, arithmetic, user input, conditionals | [`conditionals.py`](basics/conditionals.py) |
| [`lists_and_dicts`](lists_and_dicts) | Lists, slicing, dictionaries, nested data | [`date_formatter.py`](lists_and_dicts/date_formatter.py) |
| [`loops`](loops) | `for` and `while` loops, list comprehensions | [`movie_tickets.py`](loops/movie_tickets.py) |
| [`functions`](functions) | Default, keyword and optional arguments, return values | [`name_formatter.py`](functions/name_formatter.py) |
| [`classes`](classes) | Classes, inheritance, composition, modules | [`car.py`](classes/car.py) |
| [`files_and_exceptions`](files_and_exceptions) | Reading and writing files, handling errors | [`division_calculator.py`](files_and_exceptions/division_calculator.py) |
| [`tests`](tests) | Unit tests with pytest | [`test_classes.py`](tests/test_classes.py) |

## Run a script

You need Python 3.10 or later. The scripts use only the standard library.

```bash
git clone https://github.com/ArhinStein/Python_Beginner_Exercises.git
cd Python_Beginner_Exercises
python -m classes.car_demo
```

Run the other scripts the same way from the main folder: `python -m folder.script_name`, without `.py`. `basics.turtle_drawing` opens a window, so it needs a desktop and Tkinter.

## Run the checks

```bash
pip install -r requirements-dev.txt
pytest
ruff check .
ruff format --check .
```

GitHub Actions runs the same checks on every pull request and every push to `master`.
