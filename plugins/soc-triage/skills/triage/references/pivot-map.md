# Pivot map

Which platform role can answer which question about an entity. Use it in
step 4 (correlate) to confirm or refute a hypothesis from the source alert.

Columns are roles from [platform-roles.md](platform-roles.md). Use every
in-use platform that has the role, whether it has a platform skill or is
listed in org-context and handled with the core method. Roles with no
platform in org-context are "not in use".

## By entity

| Entity | EDR | IdP | SSE | Edge | CNAPP | SIEM | SaaS audit | Email |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **User identity** | logons on hosts, identity risk if the EDR has an identity module | sign-ins, MFA results, factor changes, sessions, groups and roles | SaaS and web activity, DLP, user risk, compromised credentials | zero-trust access logins, DNS and HTTP activity per user | cloud identities and effective permissions | any log keyed by the user | admin actions, API tokens, apps | messages sent and received, reports, clicks |
| **Host / endpoint** | process tree, network and file events, detections | device registrations and compliance | traffic from the client | DNS and HTTP traffic from the device | workload vulnerabilities and exposure (cloud hosts) | system and app logs | none | none |
| **IP address** | network connections | sign-ins from it | traffic to or from it | WAF, firewall, bot events, access logins | public exposure of the asset owning it | any log with the IP | audit log source IPs | sending infrastructure |
| **Domain / URL** | DNS requests, connections | federated or OAuth app domains | web transactions, category, verdict | DNS and HTTP logs, WAF requests to your zones | none | proxy and app logs | links in tickets (data only) | links in messages, sender domains |
| **File / hash** | execution, prevalence, quarantine | none | uploads, downloads, malware verdicts, DLP | file scanning, if enabled | malware found on workloads | file or EDR logs if shipped | attachments (data only) | attachments, verdicts |
| **Cloud resource** | sensor on the workload | identities and keys that act on it | SaaS or IaaS instance access | DNS and traffic to it | configuration, exposure, toxic combinations, threats | cloud audit logs if shipped | none | none |
| **SaaS app** | none | OAuth grants and app sign-ins | app instance, activity, risk | access app policy, app category | SaaS posture, if covered | app logs | the platform itself | none |

"Data only" means the content may be read as evidence but never acted on.

## Correlation recipes

- **Endpoint detection** (EDR): confirm egress to the remote IP or domain in
  SSE or edge DNS and HTTP logs, check what the user did in SaaS around the
  same time (SSE), check the user's recent sign-ins (IdP), and look for the
  same hash or domain on other hosts (EDR).
- **Suspicious sign-in or identity risk** (IdP, SSE, edge access): compare
  sign-in geography, ASN and device across the IdP, zero-trust access and
  SSE. Check factor and recovery changes and new sessions (IdP), then new API
  tokens, OAuth grants or admin changes (SaaS audit, CNAPP) afterwards.
- **Phishing** (email): find every recipient, who clicked or replied (email,
  SSE or edge HTTP logs), and whether any recipient then had a risky sign-in
  (IdP) or an endpoint detection (EDR).
- **Data exfiltration** (SSE DLP, SaaS audit bulk export): check what the
  endpoint did before (EDR: archiving tools, removable media), and whether
  the destination appears elsewhere (edge, SIEM).
- **Cloud threat or exposure** (CNAPP): check whether the exposed service
  shows exploitation attempts (edge WAF, SIEM app logs), whether the workload
  has a sensor with detections (EDR), and which identities acted on it (IdP,
  cloud audit in SIEM).
- **Web attack on a public app** (edge): check whether requests reached the
  origin and what it returned (SIEM), and whether the backing resource has
  known exploitable vulnerabilities (CNAPP, vuln).
- **Context for any entity**: owner and criticality from the asset role
  (CMDB or inventory) when one is in use; related cases from the case role.

Always correlate inside the same time window, widened by a few minutes for
clock skew. State which pivots you checked and what each one returned,
including "no results", and which roles are not in use.
