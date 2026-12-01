import argparse
import importlib
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DAYS_DIR = ROOT / 'days'
DATA_DIR = ROOT / 'data'


def confirm(question):
    """Ask a yes/no question on the terminal. Anything but y/yes (or no terminal at all) counts as no."""
    try:
        answer = input(f'{question} [y/N] ')
    except EOFError:
        return False
    return answer.strip().lower() in ('y', 'yes')


def create_day(day):
    """Create days/dNN.py from the template, plus empty data/dNN.txt and data/dNN_example.txt.
    Files that already exist are left untouched."""
    template = (DAYS_DIR / 'd00.py').read_text()
    files = {
        DAYS_DIR / f'd{day:02}.py': template,
        DATA_DIR / f'd{day:02}.txt': '',
        DATA_DIR / f'd{day:02}_example.txt': '',
    }
    for path, content in files.items():
        if path.exists():
            continue
        path.write_text(content)
        print(f'Created {path.relative_to(ROOT).as_posix()}')


def load(module, day, example=False):
    """Read data/dNN.txt (or data/dNN_example.txt) and parse it with the day's parse(), if it has one."""
    suffix = '_example' if example else ''
    path = DATA_DIR / f'd{day:02}{suffix}.txt'
    if not path.exists():
        raise FileNotFoundError(f'Missing input file: {path}')
    text = path.read_text()
    parse = getattr(module, 'parse', str.splitlines)
    return parse(text)


def run(module, day, task=None, example=False):
    """Run task 1, task 2, or both if task is None."""
    for number in [task] if task else [1, 2]:
        # Fresh data for each task, so a task that modifies its input won't affect the other one.
        data = load(module, day, example)
        result = getattr(module, f'task{number}')(data)
        print(f'Task {number}: {result}')


def main():
    parser = argparse.ArgumentParser(description='Run an Advent of Code solution.')
    parser.add_argument('-d', '--day', type=int, default=date.today().day,
                        help='day to run (default: today)')
    parser.add_argument('-t', '--task', type=int, choices=[1, 2],
                        help='run only this task (default: both)')
    parser.add_argument('-e', '--example', action='store_true',
                        help='use data/dNN_example.txt instead of the real input')
    args = parser.parse_args()

    name = f'days.d{args.day:02}'
    try:
        module = importlib.import_module(name)
    except ModuleNotFoundError as e:
        if e.name != name:
            raise
        if confirm(f'Day {args.day} does not exist yet. Create its files?'):
            create_day(args.day)
            print('Paste your puzzle input and the example into the data files, then run again.')
            return
        parser.exit(1, f'No solution for day {args.day}.\n')

    print(f'Day {args.day:02}{" (example)" if args.example else ""}')
    print('-' * 30)
    try:
        run(module, args.day, task=args.task, example=args.example)
    except FileNotFoundError as e:
        parser.exit(1, f'{e}\n')


if __name__ == '__main__':
    main()
