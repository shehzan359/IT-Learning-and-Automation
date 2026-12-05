# Disk space monitor

## The reported issue
“Every time I save a file, Windows says the disk is full.” The help desk discovers that the user does not know which drive is running low.

## Automation resolution
Run a read-only check on each fixed drive, compare free space with a chosen threshold, and report the drive and free percentage. Start with a warning at 15%; tune the threshold to the environment. Do not automatically delete files.

## Practical starter
~~~python
import shutil

for path in ("/",):
    usage = shutil.disk_usage(path)
    free_percent = usage.free / usage.total * 100
    status = "LOW" if free_percent < 15 else "OK"
    print(f"{path}: {free_percent:.1f}% free [{status}]")
~~~
For Windows, use a drive root such as C:\. To monitor several volumes, enumerate them with an approved platform-specific method.

## Verify
Test against a small temporary volume or a configurable threshold. Confirm normal and low-space cases produce clear output. Log timestamp, device, and result; exclude personal filenames. Escalate the report for review before cleanup.
