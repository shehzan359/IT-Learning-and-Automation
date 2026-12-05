# Data and log parsing, APIs, and reporting

## Goals
Parse structured data and simple logs, make a basic API request, and produce a small report.

## Parse CSV with the standard library
~~~python
import csv
from pathlib import Path

with Path("sample.csv").open(newline="", encoding="utf-8") as csv_file:
    for row in csv.DictReader(csv_file):
        print(row)
~~~
Use sample records. Do not include real customer or employee information in practice data.

## Parse JSON
~~~python
import json
from pathlib import Path

data = json.loads(Path("sample.json").read_text(encoding="utf-8"))
print(json.dumps(data, indent=2))
~~~
Handle malformed input with a clear error message in production scripts.

## Parse a simple log
~~~python
from pathlib import Path

for line in Path("sample.log").read_text(encoding="utf-8").splitlines():
    if "ERROR" in line:
        print(line)
~~~
Real log formats vary. Define what counts as an error and avoid printing tokens, email addresses, or personal data.

## Call an API
Python's standard library can make a simple HTTPS request:
~~~python
from urllib.request import urlopen
import json

url = "https://api.github.com"
with urlopen(url, timeout=10) as response:
    payload = json.load(response)
print(payload.get("current_user_url"))
~~~
Use only approved endpoints and follow service terms and rate limits. For authenticated APIs, keep credentials outside the source code and never log them. Add timeouts and handle HTTP and network errors.

## Reporting lab
Use a small sample CSV or JSON file, count records matching a condition, and print a summary. Keep output limited to what the task needs.

## Checkpoint
Demonstrate parsing, a useful report, and graceful behavior for malformed input or an unavailable endpoint. Do not rely on a live API for tests that should be repeatable.
