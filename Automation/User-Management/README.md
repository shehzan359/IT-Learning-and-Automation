# User management workflows

Practical workflow guides for automating employee onboarding and offboarding tasks. These examples describe process design and safe automation gates; adapt them to your identity provider, HR system, ticketing platform, and company policy.

## Workflows

- [Onboarding workflow](onboarding-workflow.md) — prepare access from an approved request and verify it with the manager.
- [Offboarding workflow](offboarding-workflow.md) — coordinate access removal, data handling, and closure checks.

## Shared controls

- Treat the approved HR or service ticket as the source of truth.
- Validate identity, effective date, manager, department, and requested access.
- Use least privilege and approved role or group mappings.
- Make automation idempotent where possible, so retrying does not create duplicate work.
- Start in dry-run mode and show planned actions before applying changes.
- Log the ticket ID, actions, timestamps, result, and operator without logging passwords, tokens, or unnecessary personal data.
- Require human approval for privileged access, exceptions, destructive actions, and any action that cannot be safely reversed.
- Verify results in the target system and record exceptions for follow-up.

Never use these workflows to create or change real accounts without authorization and the organization's identity, security, retention, and change-management procedures.
