# Missing backup report reminder

## The reported issue
“The backup team says last night’s job succeeded, but there is no report in the usual folder.” Someone currently checks the folder by hand and may notice the gap late.

## Automation resolution
At a set time, check whether the expected report exists and is recent enough. If it is missing or stale, create a clear alert for the responsible team using an approved notification channel. Start by writing the alert to a local log; configure email or chat delivery only with authorized credentials and an owner.

## Practical starter
~~~python
from datetime import datetime, timedelta
from pathlib import Path

report = Path("backup-reports/latest.txt")
max_age = timedelta(hours=26)
if not report.exists():
    print("ALERT: backup report is missing")
elif datetime.now() - datetime.fromtimestamp(report.stat().st_mtime) > max_age:
    print("ALERT: backup report is stale")
else:
    print("Backup report is present and recent")
~~~

## Verify
Test with a missing file, a fresh sample, and an old sample. Confirm time zone and expected schedule, avoid duplicate alerts, and route the message to the correct owner. A missing report should trigger investigation, not be treated as proof that a backup failed.
