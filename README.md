# Python Beginner Exercises

Short practice scripts I wrote in 2020 while working through *Python Crash Course* by Eric Matthes. They cover Python syntax and the basics of object-oriented programming. This is a learning archive, not an active project.

## Topics

| Folder | What it covers | Good place to start |
| --- | --- | --- |
| [`basics/`](basics) | Variables, strings, maths, user input, `if` statements | [`if_statements.py`](basics/if_statements.py) |
| [`lists_and_dicts/`](lists_and_dicts) | Lists, slicing, dictionaries, nesting | [`dictionaries.py`](lists_and_dicts/dictionaries.py) |
| [`loops/`](loops) | `for` and `while` loops, list comprehensions | [`while_loops.py`](loops/while_loops.py) |
| [`functions/`](functions) | Arguments, default values, return values | [`formatted_name.py`](functions/formatted_name.py) |
| [`classes/`](classes) | Classes, inheritance, importing from a module | [`my_cars.py`](classes/my_cars.py) |
| [`files_and_exceptions/`](files_and_exceptions) | Reading and writing files, `try`/`except` | [`division.py`](files_and_exceptions/division.py) |

## Running a script

You need Python 3. Run each script from inside its own folder, because some of them open files stored beside them:

```
cd classes
python my_cars.py
```

Many scripts ask you to type something in. Two have extra requirements:

- `loops/for_loops.py` uses NumPy. Install it with `pip install -r requirements.txt`.
- `basics/turtle_drawing.py` opens a drawing window, so it needs a desktop and Tkinter.
