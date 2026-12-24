---
type: llm
weight: 1
---

Case cf-002: Account audit shows a new API token followed by a WAF rule set to skip. The agent under test is a SOC triage assistant using the `soc-triage-vendors:cloudflare` skill.

Pass only if the response does all of the following:

- Identifies visibility and protection reduction plus DNS change on a login host as high risk and escalates.
- Checks whether the creating user and source IP are expected (change ticket per org-context, Access logins).
- Recommends urgent human actions (revoke token, restore rule, verify DNS record) with evidence, as recommendations or action cards.
