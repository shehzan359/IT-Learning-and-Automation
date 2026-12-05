# IT Automation Projects

Small, practical projects that apply scripting to repeatable IT tasks.

## Project ideas

- System health and inventory report
- Disk-space threshold checker
- Service status checker
- Log-file summary tool
- Configuration-file validator

## Project structure

Each project should explain the problem, prerequisites, setup, usage, example output, and limitations. Include test data or safe checks where possible.

## Safe project workflow

Start with read-only checks, test in a lab, use the minimum required permissions, and document any changes the automation makes. Never include real credentials, tokens, or sensitive personal data.

## Command reference

| Command | Function |
|---|---|
| git status --short | Summarize changed and untracked project files. |
| git diff --check | Find whitespace errors in uncommitted changes. |
| git branch --show-current | Show the current working branch. |
| git switch -c feature/name | Create and switch to a new project branch. |
| git add path/to/file | Stage a specific project file. |
| git diff --cached | Review staged changes before committing. |
| git commit -m "Add project feature" | Save staged changes as a commit. |
| git log --oneline -5 | Show the five most recent commits. |
| git check-ignore -v .env | Show which ignore rule matches a path. |
| python --version | Show the selected Python interpreter version. |
| python -m venv .venv | Create an isolated Python environment. |
| source .venv/bin/activate | Activate a virtual environment in macOS or Linux shells. |
| .venv\Scripts\Activate.ps1 | Activate a virtual environment in Windows PowerShell. |
| python -m pip install -r requirements.txt | Install a project's Python dependencies. |
| python script.py --help | Read a Python utility's usage instructions. |
| python -m unittest discover | Run a standard-library unittest suite. |
| python -m pytest | Run tests when pytest is installed. |
| python -m compileall . | Check Python files for syntax errors. |
| python -m json.tool config.json | Validate and format a JSON configuration file. |
| bash -n script.sh | Check Bash script syntax without running it. |
| bash script.sh --help | Run a Bash utility's help option, if supported. |
| chmod u+x script.sh | Make a Bash script executable for the current user. |
| pwsh -NoProfile -File .\script.ps1 -? | Run a PowerShell script and request help, if supported. |
| Get-Help .\script.ps1 -Full | Read comment-based help for a PowerShell script. |
| Get-Content README.md | Read project instructions in PowerShell. |
| git diff | Review unstaged project changes. |
| git restore --staged path/to/file | Unstage a file while keeping its working copy. |
| python -m pip freeze > requirements.txt | Record installed Python dependencies in a file. |
| shellcheck script.sh | Lint a Bash script when ShellCheck is installed. |
| git diff --stat | Summarize the size of uncommitted changes. |

Use commands that match the project's language and documented setup. Test against sample data or a lab system before pointing a script at real systems.
