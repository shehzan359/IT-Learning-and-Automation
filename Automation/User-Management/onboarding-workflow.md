# User onboarding workflow

![Onboarding workflow diagram](onboarding-workflow.svg)

## Example report
“A new analyst starts Monday. Their laptop is ready, but they cannot access email, the ticketing tool, or the team share.” The support team needs a consistent process that prevents both missing access and excessive permissions.

## Inputs
Use an approved HR record or service request containing the person's verified identity, start date, manager, department, location, job role, and approved access bundle. Confirm required fields and resolve duplicates before creating anything.

## Practical workflow
1. **Validate the request:** Check approval, identity, start date, manager, and department. Route missing or conflicting details back to the requester.
2. **Prepare a plan:** Map the job role to an approved baseline of accounts, groups, licenses, and equipment. List optional or privileged access separately.
3. **Preview:** Generate a dry-run showing the account and access changes that would be made. Do not include initial passwords or secrets in the preview.
4. **Approve exceptions:** Ask the manager or access owner to approve elevated access, unusual groups, or deviations from the standard role.
5. **Create and assign:** On the authorized start date, use approved identity-management tools to create the account and apply only approved baseline access. Use the organization's secure credential setup and MFA enrollment process.
6. **Verify:** Confirm the account is enabled, required access is present, privileged access is absent unless approved, and equipment is recorded.
7. **Notify and close:** Send setup instructions through an approved secure channel, record completion against the ticket, and list anything still pending.

## Automation design
Use a unique employee or HR identifier as the idempotency key. A retry should detect an existing account and report it for reconciliation rather than create a duplicate. Keep an audit trail of ticket ID, planned actions, approval, result, and timestamp.

## Test cases
Test a normal hire, duplicate identity, missing manager approval, future start date, unapproved privileged access, and partial failure. Confirm the workflow stops safely and reports a human action when required.
