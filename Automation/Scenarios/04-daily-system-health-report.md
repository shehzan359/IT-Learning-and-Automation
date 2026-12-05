# Daily system health report

## The reported issue
“Each morning we check five things on every lab PC, and someone always forgets one.” The team wants a consistent summary rather than a chat message assembled by hand.

## Automation resolution
Create a small read-only script that records timestamp, hostname, OS, disk free space, and selected service status. Write one report per run with a clear success or warning status. Start with a manual run; schedule it only after the output and permissions are reviewed.

## Practical starter
~~~python
from datetime import datetime, timezone
import platform
import shutil
import socket

disk = shutil.disk_usage("/")
report = {
    "time_utc": datetime.now(timezone.utc).isoformat(),
    "host": socket.gethostname(),
    "system": platform.platform(),
    "free_gib": round(disk.free / (1024 ** 3), 2),
}
for key, value in report.items():
    print(f"{key}: {value}")
~~~
On Windows, choose a Windows drive such as C:\ instead of /. Add platform-specific service checks only when the target OS is known.

## Verify
Compare a sample report with system settings. Test when a metric is unavailable. Schedule through Task Scheduler or cron under a least-privilege account, and monitor missed runs. Keep reports access-controlled and retain only what is needed.
