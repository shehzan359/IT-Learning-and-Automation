# Active Directory Group Policy Practical Guide

Group Policy Objects (GPOs) apply centrally managed settings to users and computers. Test changes in a dedicated OU before any broad rollout.

## Prerequisites

- Group Policy Management Console (GPMC)
- Permission to create, link, and edit GPOs at the target location
- Test user and computer accounts in a non-production OU

## Plan and create a GPO

Document the setting, intended scope, exclusions, and rollback plan. Check whether an existing GPO already configures the setting. In Group Policy Management (`gpmc.msc`), right-click the test OU, create and link a GPO with a clear name, then edit only the required User Configuration or Computer Configuration setting.

Optional PowerShell examples:

```powershell
Import-Module GroupPolicy
Get-GPO -All | Select-Object DisplayName,Id,GpoStatus
New-GPO -Name "Workstation - Example Setting"
New-GPLink -Name "Workstation - Example Setting" -Target "OU=TestWorkstations,DC=company,DC=local"
```

## Scope and verify

Check security filtering and ensure intended accounts have Read and Apply Group Policy permissions. Review link order, inheritance, enforcement, and WMI filters.

On a test client, refresh and inspect resultant policy:

```powershell
gpupdate /force
gpresult /r
gpresult /h "$env:TEMP\gpresult.html"
```

Use the GPMC Group Policy Results wizard or Resultant Set of Policy (RSoP) to investigate the effective settings. Roll out in stages after testing and approval.

## Troubleshooting checklist

- Is the user or computer in the linked OU?
- Is the GPO link enabled and the right configuration section enabled?
- Do security filtering, permissions, inheritance, or WMI filters affect application?
- Can the client resolve and reach a domain controller?
- What do `gpresult` and the Group Policy operational event log report?

Avoid broad or security-sensitive policy changes without testing and an approved rollout plan.