# Failed sign-in summary

## The reported issue
“Several people are locked out this morning. Can we tell whether the attempts are isolated or widespread?” The admin needs a quick summary without sending raw logs around.

## Automation resolution
Use an approved sample log, identify failed sign-in records using the actual log format, then count events by time window and source. Keep the report aggregate and redact usernames or IP addresses unless the incident responder needs them.

## Practical starter
For a simple sample file where each failed event contains the text FAILED:
~~~python
from collections import Counter
from pathlib import Path

counts = Counter()
for line in Path("sample-auth.log").read_text(encoding="utf-8").splitlines():
    if "FAILED" in line:
        source = line.split()[-1]
        counts[source] += 1

for source, total in counts.most_common():
    print(f"{source}: {total} failed attempts")
~~~
Real Windows, Linux, and identity-provider logs have different schemas. Replace the text match and source extraction with fields from the approved log source.

## Verify
Use synthetic entries with known counts. Check time boundaries, malformed lines, and redaction before sharing. Treat a spike as an alert for investigation, not proof of an attack.
