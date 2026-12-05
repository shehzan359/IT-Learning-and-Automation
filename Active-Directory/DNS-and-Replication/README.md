# DNS and Active Directory Replication

A first-response reference for diagnosing Active Directory Domain Services (AD DS) name resolution and replication. Start with read-only checks, preserve exact errors, and follow change control before making DNS or directory changes.

> AD DS relies on DNS, network connectivity, authentication, accurate time, and a healthy replication topology. A failure on one domain controller can make results appear inconsistent.

## Prerequisites

Run these checks from an approved admin workstation with RSAT or from the relevant domain controller. Some commands require elevated permissions. Limit searches to the affected domain/site when possible.

## Check DNS and domain controller discovery

### Confirm the client DNS configuration

```powershell
ipconfig /all
```

**Use case:** Check that a domain-joined client uses the organization's DNS servers and expected DNS suffix. Don't use public DNS resolvers for AD clients unless your network team directs it.

### Query AD domain controller service records

```powershell
Resolve-DnsName -Type SRV _ldap._tcp.dc._msdcs.example.com
```

**Example result**
```text
NameTarget : dc01.example.com
Port       : 389
Priority   : 0
```

**Use case:** Verify that AD's LDAP service records resolve to domain controllers. Replace the example domain with your AD DNS domain.

### Discover a domain controller

```powershell
nltest /dsgetdc:example.com
```

**Use case:** Check whether a client can locate a domain controller for the specified domain. Record the returned DC and error code.

### Run the domain controller DNS diagnostic

```powershell
dcdiag /test:dns /v
```

**Use case:** Review DNS registration, delegation, and resolution tests on a domain controller. It can take time and generates detailed output; redact internal names/IPs before sharing.

## Check replication health

### Forest-wide replication summary

```text
repadmin /replsummary
```

**Example result**
```text
Source DSA     largest delta    fails/total %%   error
DC01           00h:12m:00s      0 / 10    0
DC02           00h:12m:00s      1 / 10   10   (1722) The RPC server is unavailable.
```

**Use case:** Identify DCs with replication failures or unusually large deltas. Investigate the specific partner and naming context before remediation.

### Show inbound replication partners

```text
repadmin /showrepl DC01
```

**Use case:** Inspect the last replication attempt and status for each naming context on one DC. Capture the error code and partner.

### Query replication failures with PowerShell

```powershell
Get-ADReplicationFailure -Target DC01 | Select-Object Server,Partner,FirstFailureTime,FailureCount,LastError
```

**Use case:** Get structured failure details for a specific DC. Use `-Target *` only when a forest-wide check is justified and authorized.

### Check time service health

```text
w32tm /monitor
```

**Use case:** Compare time offsets for domain controllers. Kerberos authentication can fail when system time is significantly out of sync; check the organization's time hierarchy and logs.

## Triage sequence

1. Confirm the symptom, affected site, client/DC names, and start time.
2. Check client DNS configuration and SRV record resolution.
3. Confirm the client can discover and reach an appropriate DC.
4. Review DNS, Directory Service, System, and DFS Replication events on affected servers.
5. Compare `repadmin /replsummary` with `repadmin /showrepl` for specific partners.
6. Check time, site/subnet mapping, network/firewall changes, and planned maintenance.
7. Escalate persistent failures before forcing synchronization, changing topology, or editing DNS records.

**Avoid as first-line fixes:** Don't use `repadmin /syncall`, delete DNS records, rebuild a DC, or change firewall/replication settings just to clear a symptom.

## Microsoft references

- [Troubleshooting Active Directory replication](https://learn.microsoft.com/windows-server/identity/ad-ds/manage/troubleshoot/troubleshooting-active-directory-replication-problems)
- [Verify DNS functionality for directory replication](https://learn.microsoft.com/windows-server/identity/ad-ds/manage/troubleshoot/verify-dns-functionality-to-support-directory-replication)
- [Diagnose AD replication failures](https://learn.microsoft.com/troubleshoot/windows-server/active-directory/diagnose-replication-failures)
- [Active Directory domain join troubleshooting](https://learn.microsoft.com/troubleshoot/windows-server/identity/active-directory-domain-join-troubleshooting-guidance)
