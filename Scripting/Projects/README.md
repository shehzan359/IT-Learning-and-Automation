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
| python -m venv .venv | Create an isolated Python environment for a project. |
| python script.py --help | Read a Python utility's usage instructions. |
| python -m unittest discover | Run a project's standard-library unittest suite. |
| bash -n script.sh | Check Bash script syntax without running it. |
| bash script.sh --help | Run a Bash utility's help option, if supported. |
| pwsh -File .\\script.ps1 -? | Run a PowerShell script and request help, if it supports help. |
| Get-Content README.md | Read project instructions in PowerShell. |

Use only the commands that match the project's language and documented setup. Test against sample data or a lab system before pointing a script at real systems.
