# IT Portfolio — Patrick Williams
Documentation and code from self-directed IT projects and university coursework.
Currently studying a Bachelor of Information Technology and working toward a Level 1 help desk/service desk role. Based in Adelaide, South Australia.
---
## Projects
### Microsoft Entra ID Administration Lab
Built a standalone Microsoft Entra ID tenant and worked through the identity administration tasks that make up a large share of Level 1 service desk work.
**What I did**
- Created a dedicated lab tenant, isolated from any production directory
- Created a break-glass Global Administrator account and verified sign-in
- Created users manually, setting job title, department, office and usage location
- Provisioned users in bulk using the CSV template and bulk operations
- Created security groups per department and assigned membership
- Assigned the Helpdesk Administrator role and reviewed its permission boundaries — the role can reset passwords for non-admin users, but not for Global Administrators
- Performed an admin-initiated password reset and confirmed the forced change at next sign-in
- Generated failed and successful sign-in attempts, then analysed the sign-in logs to identify the cause of failure
**Troubleshooting encountered**
- A bulk user upload failed because the CSV was submitted with the template's example row intact, using a domain the tenant did not own. Diagnosed from the bulk operation results file and corrected the UPN suffix.
- Sign-in logs initially appeared empty after generating test sign-ins. Confirmed the correct tenant and filters, then established the cause as log ingestion delay rather than a configuration fault.
**Notes**
The tenant runs on Entra ID Free, so premium features such as Conditional Access, Privileged Identity Management and dynamic groups were out of scope. Sign-in log retention is limited to 7 days on this tier.
Documentation: [Entra-Documentation.pdf](./Entra-Documentation.pdf)
---
### On-Premises Active Directory Lab
Built a self-contained Active Directory domain on Hyper-V — a domain controller and a domain-joined Windows 11 client — to practise the on-premises directory administration behind help desk and junior sysadmin work.
**What I did**
- Built an isolated lab network on Hyper-V: an Internal virtual switch (`LabNet`) with host-based NAT (`labNAT`) on the `10.0.0.0/24` range, keeping the VMs off the real network while still providing internet access
- Created a Windows Server 2025 VM, assigned it a static IP (`10.0.0.10`), and pointed its DNS at itself — a domain controller acts as its own DNS server
- Installed the Active Directory Domain Services role and promoted the server to a domain controller, creating a new forest: `corp.williamslab.local`
- Created an Organisational Unit and a user account in Active Directory Users and Computers
- Created a Group Policy Object, linked it to the OU, and configured an interactive logon banner
- Built a Windows 11 client, pointed its DNS at the domain controller, and joined it to the domain
- Verified the environment end to end: the client appearing in ADUC, a successful domain login, `whoami` confirming domain authentication, and `gpresult /r` showing the GPO applied to the machine
**Troubleshooting encountered**
- After a reboot the domain controller lost connectivity and came up with a `169.254.x.x` APIPA address — the static configuration had not applied to the live adapter, so it had fallen back to looking for DHCP. Diagnosed with `Get-NetIPConfiguration`, re-applied the static address, and confirmed the fix with `ping 8.8.8.8`.
- The client VM fell through to PXE network boot after the "press any key to boot" prompt timed out. Resolved by resetting the VM to catch the boot prompt, with the firmware boot order as a permanent fix.
**Notes**
Built on Windows Server 2025 and Windows 11 Enterprise evaluation editions. Administration was done through the GUI (ADUC, Group Policy Management); PowerShell was used for configuration and verification. Scope was kept deliberately small — a single domain controller and one client — to demonstrate the core join-and-policy workflow rather than an elaborate build.
Documentation: [AD-Lab-Documentation.pdf](./AD-Lab-Documentation.pdf)
---
## Tools and technologies
| Area | |
| --- | --- |
| Identity | Microsoft Entra ID, Active Directory Domain Services, directory roles, Group Policy, bulk provisioning, sign-in log analysis |
| Cloud | Microsoft Azure (tenant and subscription administration, cost management) |
| Virtualisation | Hyper-V (VM provisioning, virtual switches, NAT networking) |
| Networking | TCP/IP, DNS, DHCP, VLANs, IPv4/IPv6 addressing, subnetting and VLSM, Cisco Packet Tracer |
| Programming | Python (object-oriented design, pytest, socket programming) |
| Platforms | Windows 10/11, Windows Server, Linux (Kali) |
| Version control | Git, GitHub |
---
## In progress
- Help desk ticketing system deployment (osTicket)
- Extending the Python port scanner with concurrency and structured output
---
## Contact
patrickwilliams707@outlook.com
