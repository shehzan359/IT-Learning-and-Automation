# Shell portability and platform differences

## Goals
Know when a script requires Bash and how to document operating-system differences.

## Shells are not interchangeable
Bash, Zsh, and POSIX `sh` share common features, but differ in arrays, test syntax, parameter expansion, and built-in commands. For example, `[[ ... ]]` and Bash arrays are not portable POSIX `sh` syntax. Declare the intended interpreter with a shebang such as:

```bash
#!/usr/bin/env bash
```

For a POSIX shell script, use `#!/bin/sh` and avoid Bash-only features. Do not claim portability unless you have tested each supported shell.

## Operating-system command differences
macOS uses BSD-derived utilities while many Linux systems use GNU utilities. Flags for tools such as `date`, `sed`, `stat`, and `readlink` can differ. Network commands such as `ip` may be present on Linux but not macOS.

Prefer portable shell constructs and standard options where practical. If a platform-specific command is needed:
- Detect the operating system with `uname -s`.
- Check whether the required command exists with `command -v tool`.
- Provide a clear message when the dependency is missing.
- Document the supported platforms and any behavior differences.

## Example dependency check
```bash
if ! command -v df >/dev/null 2>&1; then
  printf 'Required command df is unavailable\n' >&2
  exit 1
fi
```

## Validation lab
1. Review a script for Bash-only syntax.
2. Run `bash -n script.sh` and, if it claims POSIX compatibility, test with an available `sh`.
3. Check platform-specific commands and options.
4. Record the operating system, shell, and command versions used.
5. Update the documentation when a platform needs a different command.

## Checkpoint
State exactly which shells and operating systems your script supports. Never assume that a command behaving the same on one Mac and one Linux machine will work on every system.
