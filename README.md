# Advent of Code Python project template

A minimal Python template for [Advent of Code](https://adventofcode.com/). You write only the parsing and the two
tasks for each day. A shared runner loads the input and runs the tasks.

## Requirements

- [uv](https://docs.astral.sh/uv/)
- Python 3.12 or newer (uv installs it if missing)

## Setup

```sh
uv sync
```

This creates a `.venv` in the project folder and installs the dependencies.

## Project structure

```
main.py          # command-line runner: loads input, runs the tasks
days/
    d00.py       # template for a new day
    d01.py       # your solutions, one file per day
    ...
data/
    d01.txt          # your puzzle input for day 1
    d01_example.txt  # the example input from the puzzle description
    ...
```

## Solving a new day

1. Run the day, e.g. `uv run main.py` for today or `uv run main.py -d 7`. If the day doesn't exist yet, the runner
   asks whether to create it:

   ```
   Day 7 does not exist yet. Create its files? [y/N] y
   Created days/d07.py
   Created data/d07.txt
   Created data/d07_example.txt
   Paste your puzzle input and the example into the data files, then run again.
   ```

   `days/d07.py` is a copy of the template `days/d00.py`, and the two data files are empty. Files that already exist
   are never overwritten. Any answer other than `y` or `yes` creates nothing.

   You can also do this by hand: copy `days/d00.py` to `days/dNN.py`, where `NN` is the two-digit day, and create
   the data files yourself.
2. Paste your puzzle input into `data/dNN.txt`, and the example from the puzzle description into
   `data/dNN_example.txt`.
3. Fill in the functions in your new file:

```python
def parse(text):
    """Turn the raw input text into whatever the tasks need."""
    return text.splitlines()


def task1(data):
    return None


def task2(data):
    return None
```

- `parse(text)` gets the whole input file as one string and returns the data the tasks need. It is optional:
  if you delete it, the tasks get the input as a list of lines.
- `task1(data)` and `task2(data)` get the parsed data and return the answer, which the runner prints.
- Each task gets freshly parsed data, so modifying `data` in `task1` doesn't affect `task2`.

You don't need to import anything or write the day number anywhere. The runner finds the file by its name.

## Running

```sh
uv run main.py              # today's puzzle, both tasks
uv run main.py -d 7         # day 7
uv run main.py -d 7 -t 2    # day 7, task 2 only
uv run main.py -d 7 -e      # day 7 with the example input
```

| Option          | Meaning                                                    |
|-----------------|------------------------------------------------------------|
| `-d`, `--day`     | Day to run. Default: today's day of the month.             |
| `-t`, `--task`    | Run only task `1` or `2`. Default: both.                   |
| `-e`, `--example` | Use `data/dNN_example.txt` instead of `data/dNN.txt`.      |

Example output:

```
Day 07
------------------------------
Task 1: 3749
Task 2: 11387
```

## Puzzle inputs

The Advent of Code author asks that puzzle inputs and texts are not shared publicly, so everything in `data/` is
ignored by git (see `data/.gitignore`). Keep your inputs locally and commit only the solutions.

## Adding dependencies

```sh
uv add <package>
```

`numpy` is included by default.
