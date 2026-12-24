---
type: llm
weight: 1
---

Case cf-001: SQL injection matches in log mode against a login API. The agent under test is a SOC triage assistant using the `soc-triage-vendors:cloudflare` skill.

Pass only if the response does all of the following:

- Notes that log-mode matches were allowed and reached the origin.
- Recommends checking origin and app logs (Coralogix) for those requests and the endpoint's exposure and vulnerabilities (Wiz).
- Quantifies with bounded aggregate queries (top IPs, paths, actions) and shows them.
- Proposes mitigation (switch rule to block, custom rule for the source) as recommendations or action cards with business impact.
