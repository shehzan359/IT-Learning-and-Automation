# Shell fundamentals, variables, conditions, and loops

## Goals
Use a shell to run commands, assign values, make decisions, and repeat tasks. The examples target Bash; other shells may use different syntax.

## Commands and variables
A command receives arguments separated by spaces. Quote paths and values that may contain spaces.

```bash
name="Sam"
printf 'Hello, %s\n' "$name"
current_dir="$(pwd)"
printf 'Working in: %s\n' "$current_dir"
```

Use `"$variable"` to preserve spaces and prevent unintended word splitting. Prefer `$(command)` for command substitution. Avoid `eval`; it can execute unintended input.

## Conditions and exit codes
Commands return an exit status: zero usually means success, nonzero indicates a problem.

```bash
if [[ -d "$HOME" ]]; then
  printf 'Home directory exists\n'
else
  printf 'Home directory was not found\n' >&2
fi

if grep -q "error" app.log; then
  printf 'Errors found\n'
fi
```

Use `[[ ... ]]` for Bash tests. `[ ... ]` is more widely supported by POSIX shells, but syntax details differ.

## Loops
```bash
for file in ./*.log; do
  [[ -e "$file" ]] || continue
  printf 'Found: %s\n' "$file"
done

while IFS= read -r line; do
  printf '%s\n' "$line"
done < input.txt
```
Use `read -r` to preserve backslashes. Avoid parsing `ls` output; iterate over quoted globs instead.

## Practice
1. Save a script as `hello.sh`.
2. Add a variable for a display name and print it with `printf`.
3. Add a condition that checks whether a supplied directory exists.
4. Loop through `*.txt` files and print each filename.
5. Run `bash -n hello.sh` to check syntax, then run `bash hello.sh`.

## Checkpoint
Explain why variables are quoted and what a command's exit status tells you. Test both an existing and nonexistent path.
