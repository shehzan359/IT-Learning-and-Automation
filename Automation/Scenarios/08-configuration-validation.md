# Validate configuration before deployment

## The reported issue
“A deployment failed because the config file had a missing comma.” The team wants a quick check before a change reaches the next environment.

## Automation resolution
Validate syntax and required keys before deployment. For JSON, Python's standard library can parse the file and check required fields. For YAML, use an approved YAML parser and pin its dependency. Never print secret values in error output.

## Practical starter for JSON
~~~python
import json
from pathlib import Path

config = json.loads(Path("config.json").read_text(encoding="utf-8"))
required = {"environment", "service_name"}
missing = required - config.keys()
if missing:
    raise SystemExit(f"Missing required keys: {', '.join(sorted(missing))}")
print("Configuration is valid")
~~~
This checks JSON syntax and key presence only. Add type, allowed-value, and environment-specific checks for the real schema.

## Verify
Test a valid sample, malformed JSON, missing key, wrong value type, and an empty file. Run the validator in a pull request or deployment pipeline before the change step. Do not include production secrets in sample configuration.
