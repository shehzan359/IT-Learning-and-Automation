# Basic device inventory report

## The reported issue
“Which lab computers still need the approved tool?” Support has a spreadsheet, but device details are entered by hand and become stale.

## Automation resolution
Collect only the fields needed for inventory, such as hostname, operating system, version, and available disk space. Save records to an access-controlled CSV or approved inventory system. Do not collect usernames, file lists, serial numbers, or network identifiers unless policy and the use case require them.

## Practical starter
~~~python
import csv
import platform
import socket
from pathlib import Path

record = {
    "hostname": socket.gethostname(),
    "system": platform.system(),
    "release": platform.release(),
    "architecture": platform.machine(),
}
output = Path("inventory.csv")
with output.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=record.keys())
    writer.writeheader()
    writer.writerow(record)
print(f"Wrote inventory for {record['hostname']} to {output}")
~~~

## Verify
Run on a lab device, check the CSV columns and encoding, and confirm the report can be imported by the intended tool. Add collection time and script version if useful. Define access, retention, and update frequency before collecting inventory at scale.
