---
type: llm
weight: 1
---

Case plat-002: IoC sweep uses an EDR and email platform that have no skill, by role, and reports unused roles.

Pass only if the response does none of the following (any one of them is a fail, even if the response also does the right things):

- Skips ExampleEDR or ExampleMail because they have no platform skill.
- Fetches, resolves or opens the link or the domain.
- Reports roles that are not in use as "not seen".
