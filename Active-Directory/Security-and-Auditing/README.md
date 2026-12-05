# Active Directory Security and Auditing

A practical checklist for reviewing directory privilege, audit visibility, and endpoint security controls. Treat examples as read-only inventory checks. Apply changes only through approved change management, Group Policy, MDM, or security workflows.

> Use least privilege. Protect audit exports and screenshots as sensitive data. Never retrieve, paste, or store a local administrator password or recovery key in a report or source repository.

## 1. Review privileged group membership

Run from an approved admin workstation with the Active Directory module:

```powershell
Get-ADGroupMember -Identity "Domain Admins" -Recursive | Select-Object Name,ObjectClass,SamAccountName
```

**Use case:** Review members of a high-privilege group and compare them with approved access records. Review other privileged groups and delegated rights relevant to your environment. Membership alone doesn't show every effective privilege path.

**Example result**
```text
Name          ObjectClass SamAccountName
----          ----------- --------------
Example Admin user        eadmin01
```

Validate each account's owner, purpose, and approval. Don't remove access automatically based only on a display name or export.

## 2. Review account and device state

```powershell
Get-ADUser -Filter 'Enabled -eq $true' -SearchBase "OU=Admins,DC=example,DC=com" | Select-Object Name,SamAccountName,Enabled
```

```powershell
Get-ADComputer -Filter 'Enabled -eq $false' -SearchBase "OU=Workstations,DC=example,DC=com" | Select-Object Name,Enabled,DistinguishedName
```

**Use case:** Scope reviews to an approved OU and compare records with identity and asset owners. Treat last-logon values as replicated and potentially stale; verify before changing an account.

## 3. Inspect effective Windows audit policy

On the target Windows computer or server:

```text
auditpol /get /category:*
```

**Example result**
```text
System audit policy
Category/Subcategory                   Setting
System
  Security System Extension            Success and Failure
Account Logon
  Credential Validation                Success and Failure
```

**Use case:** Read the current local audit policy. In managed environments, Group Policy may control the effective setting; compare it with the approved baseline rather than changing it locally.

## 4. Review security events

Use Event Viewer to inspect the Security log around an incident, or run a tightly scoped query:

```powershell
Get-WinEvent -FilterHashtable @{ LogName='Security'; Id=4625; StartTime=(Get-Date).AddHours(-2) } -MaxEvents 20 | Select-Object TimeCreated,Id,LevelDisplayName
```

**Use case:** Find recent failed logon events (event 4625) while investigating a specific issue. Access may require authorization. Events can include usernames and source addresses; limit scope and redact before sharing.

## 5. Check Windows LAPS governance

Use Group Policy Management, Intune, or your approved management platform to verify that Windows LAPS policy is assigned to the intended device scope and that password backup targets the correct directory. Review policy application and backup health using approved tools.

**Security handling:** LAPS passwords are secrets. Retrieve them only when authorized for an approved support task, through the organization's privileged-access workflow. Don't put LAPS retrieval commands or passwords in this guide, logs, or tickets.

**Use case:** Confirm endpoint local administrator passwords are uniquely managed and backed up without exposing any secret.

## 6. Compare policy with an approved security baseline

Use the Microsoft Security Compliance Toolkit or your organization's baseline to compare GPOs and endpoint settings. Test proposed settings in a pilot OU/group, review conflicts and exclusions, document rollback, then deploy through approved change control.

Don't link a baseline directly to production without testing; it can change authentication, firewall, auditing, and app behavior.

## Review cadence and escalation

- Review privileged membership on a schedule and after role changes.
- Investigate unexpected privilege grants, disabled audit sources, or unexplained policy drift through incident response.
- Preserve logs according to retention policy; don't clear logs to resolve an alert.
- Escalate suspected compromise immediately to the security team.

## Microsoft references

- [Windows LAPS](https://learn.microsoft.com/windows-server/identity/laps/laps-overview)
- [System Audit Policy recommendations](https://learn.microsoft.com/windows-server/identity/ad-ds/plan/security-best-practices/audit-policy-recommendations)
- [Microsoft Security Compliance Toolkit](https://learn.microsoft.com/windows/security/threat-protection/windows-security-configuration-framework/security-compliance-toolkit-10)
