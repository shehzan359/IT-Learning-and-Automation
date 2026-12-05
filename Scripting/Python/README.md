# Python

Practical Python notes and scripts for cross-platform IT support and automation.

## Guides

- [Python fundamentals and virtual environments](01-fundamentals-and-virtual-environments.md) — core syntax, interpreter checks, and isolated dependencies.
- [System information and file-processing utilities](02-system-information-and-file-processing.md) — read-only system checks and safe handling of sample files.
- [Data and log parsing, APIs, and reporting](03-data-log-parsing-apis-and-reporting.md) — CSV, JSON, logs, HTTPS requests, and summaries.
- [Reusable scripts with clear inputs, outputs, and error handling](04-reusable-scripts-inputs-outputs-and-errors.md) — command-line arguments, validation, and useful exit behavior.

## Command reference

| Command | Function |
|---|---|
| python --version | Show the selected Python interpreter version. |
| python -m venv .venv | Create an isolated environment for project dependencies. |
| source .venv/bin/activate | Activate the environment in macOS or Linux shells. |
| .venv\Scripts\Activate.ps1 | Activate the environment in Windows PowerShell. |
| python -m pip install PACKAGE | Install a package into the active environment. |
| python -m pip list | List packages installed in the active environment. |
| python script.py --help | Display a script's command-line help. |
| python -m compileall . | Compile Python files to check for syntax errors. |
| python -m unittest discover | Discover and run tests written with unittest. |
| deactivate | Leave the active virtual environment. |

## Script checklist

Use a virtual environment for dependencies, validate inputs, handle exceptions, and avoid hard-coding credentials. Include setup instructions and test with safe sample data before using real systems.
