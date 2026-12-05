# Outdated file review list

## The reported issue
“Our lab share is getting crowded. Can we find files nobody has touched in a year?” The team wants a review list, not an automatic purge.

## Automation resolution
Scan only an explicitly configured lab folder, compare modification dates to a cutoff, and export path, last-modified date, and size to a CSV. Exclude hidden, protected, or unrelated directories. Require an owner to approve removals separately.

## Practical starter
~~~python
from datetime import datetime, timedelta
from pathlib import Path

root = Path("lab-data")
cutoff = datetime.now().timestamp() - 365 * 24 * 60 * 60
for path in root.rglob("*"):
    if path.is_file() and path.stat().st_mtime < cutoff:
        print(f"{path},{datetime.fromtimestamp(path.stat().st_mtime).date()},{path.stat().st_size}")
~~~
Write output to a review file only after confirming the target directory. For large trees, handle permission errors and avoid following links outside the intended root.

## Verify
Create recent and old sample files with known timestamps. Check the cutoff and CSV escaping for paths containing commas. Keep the script in report-only mode; do not delete, move, or change files automatically.
