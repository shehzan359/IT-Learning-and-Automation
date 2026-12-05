# System information and file-processing utilities

## Goals
Collect basic system information and process files safely with Python's standard library.

## System details
~~~python
import platform
import shutil
from pathlib import Path

print(f"System: {platform.system()} {platform.release()}")
print(f"Machine: {platform.machine()}")
disk = shutil.disk_usage(Path.home())
print(f"Free space: {disk.free / (1024 ** 3):.2f} GiB")
~~~
System details and paths may be sensitive; review output before sharing.

## Read a text file
~~~python
from pathlib import Path

path = Path("sample.txt")
if not path.is_file():
    raise FileNotFoundError(f"File not found: {path}")

for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
    print(f"{line_number}: {line}")
~~~
Specify encoding and handle missing or unreadable files. Use sample data for practice.

## Process files in a directory
~~~python
from pathlib import Path

folder = Path("sample-data")
for path in sorted(folder.glob("*.log")):
    if path.is_file():
        print(path.name, path.stat().st_size)
~~~
Avoid broad recursive scans of user or system folders. Do not overwrite or delete files in this read-only exercise.

## Guided lab
1. Create a sample-data folder and a few harmless text files.
2. Write a script that prints the hostname and free disk space.
3. List the names and sizes of text files in the sample folder.
4. Add handling for a missing folder and an empty folder.
5. Confirm the script changes no files.

## Checkpoint
Run the script with a valid folder and a missing folder. Explain how the program reports each case and which output should not be shared publicly.
