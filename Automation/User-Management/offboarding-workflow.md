# User offboarding workflow

![Offboarding workflow diagram](offboarding-workflow.svg)

## Example report
“Jordan left yesterday, but their account is still active and their manager needs the project files.” The team needs prompt access removal while preserving business data under policy.

## Inputs
Use an authorized HR separation event or service request with the verified identity, effective time, manager, and approved data-retention or transfer instructions. Treat urgent or involuntary cases according to the organization's incident and HR procedures.

## Practical workflow
1. **Validate the event:** Confirm identity, effective time, approval, and requested handling. Do not act on an ambiguous name or an unverified message.
2. **Create a time-bound plan:** List identity provider, email, VPN, remote access, cloud apps, privileged accounts, devices, and active sessions in scope.
3. **Preview and approve:** Show planned changes and route exceptions, legal holds, or data-transfer requests to the authorized owners.
4. **At the approved time, remove access:** Disable or suspend access using approved tools, revoke sessions and credentials as policy requires, and remove access tokens or keys under the relevant procedure.
5. **Preserve and transfer data:** Apply retention, legal hold, mailbox, and file-transfer rules. Confirm the destination and owner before transferring data.
6. **Recover assets:** Record devices and other company property for return or reassignment. Do not wipe a device until ownership, backup, and retention requirements are confirmed.
7. **Verify and close:** Check each system for the expected access state, record exceptions, notify responsible owners, and close the ticket after evidence is captured.

## Automation design
Use a checklist of systems with clear owners and completion states. Make retries safe and log the ticket ID, effective time, action result, and verification evidence. Do not hard-delete accounts or data by default; preserve records according to policy.

## Test cases
Test immediate and future effective times, duplicate requests, an account that is already disabled, a system timeout, a legal hold, and a failed access-removal step. The workflow should flag incomplete access removal and require a human owner to resolve it.
