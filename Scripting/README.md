# Scripting for IT and IT Automation

Scripting helps IT teams perform repeatable tasks consistently, reduce manual effort, and gather useful information about systems. This section introduces scripting concepts and practical automation for everyday IT support and administration.

## What scripting can help with

- Collect system, disk, network, and service information.
- Check configuration and report issues.
- Organize files and process routine data.
- Automate repeatable setup, maintenance, and reporting tasks.
- Connect tools and services through command-line utilities or APIs.

## Common scripting tools

| Tool | Common IT uses |
|---|---|
| PowerShell | Windows administration, Microsoft services, and structured system management |
| Bash or shell | macOS and Linux command-line tasks and system utilities |
| Python | Cross-platform scripts, data processing, APIs, and automation workflows |

Choose a tool based on the operating system, task, available permissions, and the tools already used by the team.

## A reliable automation workflow

1. **Define the task:** Describe the manual steps, expected result, and who will use the script.
2. **Start with a read-only check:** Gather information before automating changes.
3. **Plan inputs and outcomes:** Identify required parameters, normal results, and possible errors.
4. **Test safely:** Use sample data or a lab system before running against real devices.
5. **Add clear output:** Report what the script checked, what it changed, and what needs attention.
6. **Document and maintain:** Include prerequisites, usage examples, limitations, and an owner.
7. **Review before scheduling:** Confirm permissions, logging, failure handling, and recovery steps.

## Good scripting practice

- Use the minimum permissions needed.
- Validate input and handle errors explicitly.
- Make scripts safe to run more than once when possible.
- Use a preview or confirmation option before making significant changes.
- Keep credentials and tokens out of source files, command history, and logs.
- Log useful results without collecting unnecessary personal or sensitive data.
- Test updates in a non-production environment and follow change-management policy.

## Example learning projects

- Create a read-only system information report.
- Check free disk space and flag systems below a chosen threshold.
- Verify a list of required services and produce a status report.
- Organize sample files by type and write a summary of the changes.
- Validate a configuration file and explain any errors found.

Start with small, observable tasks. Add automation only after the manual process is understood and the outcome can be checked.
