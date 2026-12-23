# Platform roles

Every security platform the skills use has one or more **roles**. Roles let
the skills treat similar tools the same way: an EDR from any vendor answers
the same questions about a host, and an IdP from any vendor answers the same
questions about a sign-in.

This plugin names no vendors. Teams declare each platform they use, with its
roles, in org-context. Platform skills (the optional `soc-triage-vendors`
plugin, or skills in the team's private overlay) state their roles on a
`Role:` line.

## Roles

| Role | What it answers | Typical platforms |
| --- | --- | --- |
| `edr` | processes, files, network and logons on endpoints and workloads; host containment | endpoint protection, EDR or XDR |
| `siem` | free queries over centralized logs from many sources; detections built on them | log analytics or SIEM, a security data lake |
| `idp` | sign-ins, MFA and factor changes, sessions, group and role membership | identity provider, SSO, directory |
| `sse` | web and SaaS activity, DLP, CASB, user risk, egress through a proxy or client | secure web gateway, CASB, DLP, SSE or SASE client |
| `edge` | WAF, CDN, bots, DDoS, DNS and zero-trust access in front of apps | WAF, CDN, DNS or zero-trust access proxy |
| `cnapp` | cloud configuration, exposure, identities and permissions, cloud threats | CNAPP, CSPM or cloud workload protection |
| `email` | message delivery, senders, attachments, user reports, quarantine | email security gateway or cloud mail security |
| `saas-audit` | admin and audit logs of a business SaaS platform | audit logs of a collaboration, code or business SaaS platform |
| `case` | tickets and cases: read history, write notes (writes are gated) | ticketing, ITSM or case management |
| `ti` | reputation and context for indicators from connected intel sources | threat-intelligence platform or an intel module of another tool |
| `vuln` | vulnerabilities on an asset or by CVE | vulnerability scanner, CNAPP or EDR vulnerability module |
| `asset` | asset, owner, business criticality and environment (CMDB, inventory) | CMDB or asset inventory |

A platform can have several roles (for example `edr, ti, vuln`). Use the role
names exactly as written here in org-context and in skills. If org-context
gives no role for a platform, use the `Role:` line of its skill; if there is
none, ask the analyst.

## How the skills use roles

- **Routing.** The org-context platform table names each platform's roles
  and, optionally, the skill that covers it. A platform with an org skill is
  triaged with that skill (or with an installed skill whose `Role:` line
  matches). A platform without one is triaged with
  [methodology.md](methodology.md) and the questions for its role.
- **Correlation and sweeps.** When the pivot map or the IoC sweep matrix asks
  a question of a role, ask it of every in-use platform that has that role.
- **Not in use.** A role with no platform in org-context is recorded as
  "not in use" in pivots and sweeps, not as "not checked". Without
  org-context, record "not checked: no tool".

## Questions per role (no dedicated skill)

Use these with the generic methodology when a platform has no skill.

| Role | Decisive questions |
| --- | --- |
| `edr` | Parent chain and command line? Executed or only written? Prevalence? Blocked or detect only? Network and child processes after? |
| `siem` | Which sources are in the data and is any missing in the window? What does the aggregate look like before sampling? |
| `idp` | New device, location or ASN? MFA method and result? Factor or recovery changes? Session or token reuse from another IP? Privileged group changes? |
| `sse` | Managed or personal app instance? Volume compared with baseline? DLP match and policy action? Was traffic steered at the time? |
| `edge` | Blocked, challenged or only logged? Did requests reach the origin and what did it return? |
| `cnapp` | Internet exposure, permissions and sensitive data together? Is the finding current? Runtime activity on the resource? |
| `email` | Delivered or blocked? Who else received it? Who clicked or replied? Was it reported or quarantined? |
| `saas-audit` | Who acted, from where, with which token or app? Bulk export, sharing or permission change? |
| `case` | Related open and past cases for the same entities? |
| `ti` | Source, age and confidence of the context? Shared infrastructure? |
| `vuln` | Exploitable and reachable? Known exploited? Patch state? |
| `asset` | Owner, environment, criticality, expected software and users? |
