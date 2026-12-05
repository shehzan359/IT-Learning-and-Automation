# Required service health check

## The reported issue
“The printer queue is stuck again.” Support finds that the print service has stopped, but the same check is repeated manually on several workstations.

## Automation resolution
Maintain an approved list of required service names. Query status on the target system and report missing or stopped services. Begin with reporting only; restarting services can interrupt work and should require an approved change or human confirmation.

## Practical starter for Windows
~~~powershell
$required = @('Spooler', 'w32time')
foreach ($name in $required) {
    $service = Get-Service -Name $name -ErrorAction SilentlyContinue
    if (-not $service) {
        [pscustomobject]@{ Name = $name; Status = 'Not found' }
    } else {
        [pscustomobject]@{ Name = $name; Status = $service.Status }
    }
}
~~~
For Linux, an equivalent read-only check can use systemctl is-active SERVICE, with the service list adapted to that system.

## Verify
Test with a known running service, a stopped lab service, and an invalid name. Include device name, time, and status in the report. Do not expose service configuration or credentials.
