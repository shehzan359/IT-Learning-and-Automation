# Microsoft 365 and Active Directory administration examples

## Scope and prerequisites
Microsoft 365 and Active Directory commands can change accounts, licenses, groups, and access. Use a lab tenant or test domain, an authorized account, and your organization's change process. Begin with read-only queries and confirm the connected tenant or domain before acting.

## Active Directory: read-only examples
On a managed Windows system with the RSAT Active Directory module:
~~~powershell
Import-Module ActiveDirectory
Get-ADDomain
Get-ADUser -Identity 'jsmith' -Properties Department,Title,Enabled |
  Select-Object SamAccountName, Department, Title, Enabled
Get-ADGroupMember -Identity 'IT-Helpdesk' |
  Select-Object Name, SamAccountName, ObjectClass
~~~
Use specific identities and properties. Broad queries such as -Filter * can return large datasets.

## Microsoft 365: read-only example
Microsoft 365 administration modules and authentication methods change over time. Install only approved modules and follow current Microsoft guidance. With the Microsoft Graph PowerShell SDK already approved and installed:
~~~powershell
Connect-MgGraph -Scopes 'User.Read.All'
Get-MgContext
Get-MgUser -Top 10 -Property Id,DisplayName,UserPrincipalName |
  Select-Object DisplayName, UserPrincipalName
Disconnect-MgGraph
~~~
Request only the permissions needed. Check the signed-in tenant with Get-MgContext; do not paste access tokens or user data into logs or notes.

## Safe lab exercise
1. Confirm you are in a designated lab tenant or test domain.
2. Run only read-only queries for one known test user and group.
3. Inspect the returned properties and limit output.
4. Record the required module, permissions, and expected result.
5. Disconnect and remove lab access when finished.

## Checkpoint
Document the tenant/domain, identity used, permissions requested, data returned, and verification method. Do not use account creation, deletion, password reset, group membership changes, or license assignment in a production environment for practice.
