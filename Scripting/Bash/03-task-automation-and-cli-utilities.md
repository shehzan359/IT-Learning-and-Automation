# Small task automation and reusable command-line utilities

## Goals
Turn a repeated manual task into a small Bash script with clear inputs, output, and failure handling.

## A starter utility
This example counts lines in a supplied text file and handles a missing argument or file:

```bash
#!/usr/bin/env bash
set -u

if [[ $# -ne 1 ]]; then
  printf 'Usage: %s FILE\n' "$0" >&2
  exit 2
fi

file=$1
if [[ ! -f "$file" ]]; then
  printf 'Error: file not found: %s\n' "$file" >&2
  exit 1
fi

wc -l < "$file"
```

Save as `count-lines.sh`, then run:
```bash
bash -n count-lines.sh
bash count-lines.sh sample.txt
```
The script reports usage errors to standard error and returns a nonzero exit code for failure.

## Build a safe automation
1. Identify one repeated task and write down its manual steps.
2. Decide what inputs the script needs and what it should report.
3. Start with a read-only version.
4. Validate arguments and check required commands are installed.
5. Add logging only for useful operational details.
6. Test normal, missing, and invalid inputs using sample data.
7. Document how to run it and what it does not do.

## Reusability
Use functions for repeated logic, named variables for configurable values, and a help or usage message. Avoid hard-coded user-specific paths. Quote variable expansions. For scripts that change files, add a dry-run mode or explicit confirmation and test on disposable copies first.

## Practice
Make a utility that accepts a directory and reports the number of regular files directly inside it. Test with an empty directory, a directory containing spaces in its name, and an invalid path.

## Checkpoint
The utility should explain its usage, handle errors clearly, and avoid making changes outside the supplied test directory.
