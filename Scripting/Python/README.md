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
| python -c "print('hello')" | Run a short Python expression. |
| python script.py | Run a Python script. |
| python script.py --help | Display a script's command-line help. |
| python -m venv .venv | Create an isolated environment for dependencies. |
| source .venv/bin/activate | Activate a virtual environment in macOS or Linux shells. |
| .venv\Scripts\Activate.ps1 | Activate a virtual environment in Windows PowerShell. |
| deactivate | Leave the active virtual environment. |
| python -m pip --version | Show pip version and the Python environment it uses. |
| python -m pip install PACKAGE | Install a package into the active environment. |
| python -m pip uninstall PACKAGE | Remove a package from the active environment. |
| python -m pip list | List installed packages. |
| python -m pip show PACKAGE | Show metadata for an installed package. |
| python -m pip freeze | List installed packages in requirements format. |
| python -m pip install -r requirements.txt | Install dependencies listed in a requirements file. |
| python -m compileall . | Compile Python files to check for syntax errors. |
| python -m unittest discover | Discover and run tests written with unittest. |
| python -m unittest test_file.py | Run a unittest module. |
| python -m pytest | Run tests when pytest is installed. |
| python -m doctest script.py | Run examples embedded in a module's docstrings. |
| python -m json.tool data.json | Validate and pretty-print JSON. |
| python -m pydoc pathlib | Display documentation for a Python module. |
| python -m timeit "sum(range(100))" | Time a short Python expression. |
| python -m cProfile script.py | Profile a script to find where it spends time. |
| python -m pdb script.py | Run a script in the interactive debugger. |
| python -m zipfile -l archive.zip | List files inside a ZIP archive. |
| python -m tokenize script.py | Display Python lexical tokens for debugging. |
| python -m site | Show Python site-package locations. |
| python -m sysconfig | Display Python build and configuration details. |
| python -m http.server 8000 | Start a simple local file server; use only in a trusted test folder. |
| where python | Find Python executables on Windows. |
| which python3 | Find the Python executable on macOS or Linux. |
| py -0p | List Python installations known to the Windows launcher. |

## Script checklist

Use a virtual environment for dependencies, validate inputs, handle exceptions, and avoid hard-coding credentials. Include setup instructions and test with safe sample data before using real systems.
