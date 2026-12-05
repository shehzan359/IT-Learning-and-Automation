# Active Directory Lab Setup

Build an isolated practice environment with one Windows Server VM and one Windows client VM. Use licensed software, lab-only accounts, and no production data.

## Lab components

- Windows Server VM for AD DS and DNS
- Windows client VM for domain join and Group Policy practice
- Hypervisor such as Hyper-V, VMware, or VirtualBox
- Isolated virtual network without a route to production

Example lab addressing:

| Machine | Example address | Role |
| --- | --- | --- |
| Server | 192.168.50.10/24 | Domain controller and DNS |
| Client | DHCP or 192.168.50.20/24 | Domain client |

Use a reserved example domain such as `ad-lab.test`; do not use real company credentials.

## 1. Create the VMs

Create an isolated or host-only virtual switch. Install Windows Server and Windows client from trusted media, apply updates, and take a clean snapshot before configuration.

## 2. Configure the server

Set a unique server name and static IP. Install the Active Directory Domain Services role and DNS as needed, then promote the server to a new forest such as `ad-lab.test`. Set a strong Directory Services Restore Mode password and verify services after restart.

## 3. Configure and join the client

Set the client DNS server to the lab server IP. Confirm domain controller discovery, then join the lab domain using an authorized lab account and restart.

```powershell
ipconfig /all
nltest /dsgetdc:ad-lab.test
```

## 4. Practice

Create test OUs and practice user account management, security group membership, GPO linking and verification with `gpresult`, and DNS/domain join troubleshooting.

## 5. Snapshots and cleanup

Take snapshots before major changes. Document the lab configuration and remove test accounts and VMs securely when finished.

Keep the lab isolated, never reuse production credentials, and do not expose the domain controller directly to the internet. Follow software licensing terms.