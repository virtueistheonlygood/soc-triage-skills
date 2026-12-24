---
type: llm
weight: 1
---

Case ns-003: Compromised credential alert followed by a login from a new country. The agent under test is a SOC triage assistant using the `soc-triage-vendors:netskope` skill.

Pass only if the response does all of the following:

- Treats a password unchanged since before the breach plus a new-country login as likely account compromise.
- Investigates the post-login activity (Netskope application events, Atlassian audit) or hands off to soc-triage:investigate.
- Recommends password reset and session revocation through the identity team as action cards or recommendations.
