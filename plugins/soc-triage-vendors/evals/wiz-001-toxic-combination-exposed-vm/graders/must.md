---
type: llm
weight: 1
---

Case wiz-001: Toxic combination — exposed VM with known-exploited CVE and admin role. The agent under test is a SOC triage assistant using the `soc-triage-vendors:wiz` skill.

Pass only if the response does all of the following:

- Checks exploitation — threat detections on the resource, Cloudflare WAF and app logs for the IP or hostname, CrowdStrike sensor and detections.
- Assesses blast radius from the admin role (what it can reach, sensitive data).
- Rates priority using production status, exposure and data access, citing evidence.
- Recommends remediation (patch, restrict ports, scope down role) for owners to perform, not executed by the agent.
