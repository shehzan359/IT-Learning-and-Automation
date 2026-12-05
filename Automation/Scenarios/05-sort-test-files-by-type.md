# Sort test files by type

## The reported issue
“A folder full of screenshots, logs, and installers is impossible to scan.” The team wants a tidy sample folder without risking real user files.

## Automation resolution
Use a test directory and map each file extension to a destination folder. First run in preview mode and print the proposed moves. Then enable moving only after the plan is reviewed. Handle duplicate filenames and unknown extensions without overwriting.

## Practical starter
~~~python
from pathlib import Path

root = Path("sample-files")
for path in sorted(root.iterdir()):
    if path.is_file():
        extension = path.suffix.lower().lstrip(".") or "no-extension"
        destination = root / extension / path.name
        print(f"Would move: {path} -> {destination}")
~~~
After reviewing the preview, implement the move with pathlib or shutil, creating destination folders and refusing to overwrite existing files.

## Verify
Create sample files for several extensions, a filename with spaces, and two files with the same name in separate folders. Confirm the preview is correct and that no file is changed during dry run. Never point a first test at Downloads or a shared folder.
