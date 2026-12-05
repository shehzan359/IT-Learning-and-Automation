# Reusable scripts with clear inputs, outputs, and error handling

## Goals
Build a command-line utility with documented arguments, validation, predictable output, and useful error handling.

## Example utility
This read-only script counts lines in a text file:
~~~python
import argparse
from pathlib import Path
import sys

def count_lines(path: Path) -> int:
    with path.open(encoding="utf-8") as file:
        return sum(1 for _ in file)

def main() -> int:
    parser = argparse.ArgumentParser(description="Count lines in a UTF-8 text file.")
    parser.add_argument("file", type=Path, help="path to the input file")
    args = parser.parse_args()

    if not args.file.is_file():
        print(f"Error: file not found: {args.file}", file=sys.stderr)
        return 1

    try:
        print(count_lines(args.file))
    except (OSError, UnicodeError) as error:
        print(f"Error reading {args.file}: {error}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
~~~

Run it with:
~~~bash
python count_lines.py sample.txt
python count_lines.py --help
~~~

## Design checklist
- Use argparse for named or positional command-line arguments.
- Validate paths, ranges, and required settings before work begins.
- Return a clear exit code and send errors to standard error.
- Keep functions small and make output easy to reuse.
- Add timeouts and error handling for network calls.
- Document prerequisites, examples, and limitations.

## Practice
Add an optional flag that reports word count too. Test a valid file, a missing file, an empty file, and a file with non-UTF-8 content. Confirm expected output and exit codes.

## Checkpoint
A new user should understand how to run the script from its help message, what output it returns, and what happens when input is invalid.
