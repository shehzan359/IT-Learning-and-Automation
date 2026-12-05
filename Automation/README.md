# IT Automation

## The Ticket That Fixed Itself

At 8:59, Alex opened a ticket: “My laptop is slow.”  
At 9:00, a tiny script checked disk space and found 400 downloads named final-final-really-final.zip.  
It politely listed the files and asked before cleanup.  
Alex clicked “Review,” freed up space, and closed the ticket.  
The script asked for a raise. Alex gave it a shorter runtime.

## Small automation ideas

- Check disk space and report low storage.
- Summarize failed sign-in attempts from a sample log.
- Verify that required services are running.
- Create a daily system health report.
- Sort a folder of test files by file type.
- Check whether a list of approved websites is reachable.
- Find outdated files in a lab folder and prepare a review list.
- Validate a configuration file before deployment.
- Remind the team when a backup report is missing.
- Gather basic device details for an inventory report.

Start with read-only checks. Test with sample data, explain what the script will do, and ask before it changes or deletes anything. Never include passwords, tokens, or private user data in a script or report.


## Practical scenarios

- [disk space monitor](Scenarios/01-disk-space-monitor.md)
- [failed sign in summary](Scenarios/02-failed-sign-in-summary.md)
- [service health check](Scenarios/03-service-health-check.md)
- [daily system health report](Scenarios/04-daily-system-health-report.md)
- [sort test files by type](Scenarios/05-sort-test-files-by-type.md)
- [approved website check](Scenarios/06-approved-website-check.md)
- [outdated file review list](Scenarios/07-outdated-file-review-list.md)
- [configuration validation](Scenarios/08-configuration-validation.md)
- [missing backup report reminder](Scenarios/09-missing-backup-report-reminder.md)
- [device inventory report](Scenarios/10-device-inventory-report.md)


## User management workflows

- [User management overview](User-Management/README.md)
- [Onboarding workflow](User-Management/onboarding-workflow.md)
- [Offboarding workflow](User-Management/offboarding-workflow.md)
