# MITRE ATT&CK mapping

Map observed behavior, not the alert title. Use the most specific
sub-technique the evidence supports, and only techniques you can point to
evidence for. If a vendor already provides a mapping, check it against the
evidence rather than copying it.

## Common mappings by source

| Observation | Technique |
| --- | --- |
| Phishing email or link led to the activity | T1566 Phishing |
| Login with valid stolen credentials | T1078 Valid Accounts (T1078.004 Cloud Accounts) |
| MFA push fatigue | T1621 Multi-Factor Authentication Request Generation |
| Session cookie theft or replay | T1539 Steal Web Session Cookie, T1550.004 Web Session Cookie |
| OAuth or API token abuse | T1528 Steal Application Access Token |
| Password spraying or brute force | T1110 Brute Force |
| PowerShell, shell or script execution | T1059 Command and Scripting Interpreter (.001 PowerShell, .004 Unix Shell) |
| Credential dumping (LSASS, SAM) | T1003 OS Credential Dumping |
| Tool download to host | T1105 Ingress Tool Transfer |
| Persistence via scheduled task or autostart | T1053 Scheduled Task/Job, T1547 Boot or Logon Autostart Execution |
| EDR, logging or firewall tampering | T1562 Impair Defenses (.001 Disable or Modify Tools) |
| New account or permission change | T1136 Create Account, T1098 Account Manipulation |
| C2 over web protocols | T1071.001 Application Layer Protocol: Web Protocols |
| Upload to personal cloud storage | T1567.002 Exfiltration to Cloud Storage |
| Exfiltration over another protocol | T1048 Exfiltration Over Alternative Protocol |
| Wiki, code or ticket repository harvesting | T1213 Data from Information Repositories and its sub-techniques |
| Code repository harvesting | T1213.003 Code Repositories |
| Cloud storage data access | T1530 Data from Cloud Storage |
| Cloud metadata credential theft | T1552.005 Cloud Instance Metadata API |
| Cloud discovery | T1580 Cloud Infrastructure Discovery |
| Cryptomining on cloud workloads | T1496 Resource Hijacking |
| Exploitation of a public web app | T1190 Exploit Public-Facing Application |
| Scanning of public assets | T1595 Active Scanning |
| Ransomware encryption | T1486 Data Encrypted for Impact |

Check an ID on attack.mitre.org if unsure. Do not invent technique numbers.
