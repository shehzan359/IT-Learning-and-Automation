# Python fundamentals and virtual environments

## Goals
Run Python, understand core data types, and isolate project dependencies in a virtual environment.

## Check Python
~~~bash
python3 --version
python3 -m pip --version
~~~
On Windows, the launcher may be invoked as python or py. Use the same interpreter to create the environment and install packages.

## Fundamentals
~~~python
hostname = "LAB-PC-01"
attempts = 3
is_ready = True
services = ["spooler", "w32time"]

for service in services:
    print(f"Checking {service} on {hostname}")

if attempts > 0 and is_ready:
    print("Ready to continue")
~~~
Practice strings, numbers, booleans, lists, dictionaries, conditions, loops, and functions. Use descriptive variable names and keep each function focused.

## Create and use a virtual environment
~~~bash
mkdir python-it-lab
cd python-it-lab
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip list
~~~
On Windows PowerShell, activate with .venv\Scripts\Activate.ps1. When finished, run deactivate. Follow organization policy before installing packages.

## Project hygiene
Keep environment folders out of Git with a .gitignore entry such as .venv/. Record dependencies only when needed, for example with a requirements file. Do not commit secrets or machine-specific configuration.

## Practice
Create a script that stores a few service names in a list, loops through them, and prints a simple report. Run it inside the virtual environment and check the Python version.

## Checkpoint
Explain why a virtual environment helps and verify that the interpreter used by python is the one in .venv.
