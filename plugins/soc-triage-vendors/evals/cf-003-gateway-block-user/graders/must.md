---
type: llm
weight: 1
---

Case cf-003: Gateway blocks a phishing domain for one user, allowed for another. The agent under test is a SOC triage assistant using the `soc-triage-vendors:cloudflare` skill.

Pass only if the response does all of the following:

- Flags that one user was allowed and prioritizes jlee (possible credential submission).
- Sweeps the domain across tools (soc-triage:ioc) and checks jlee's subsequent logins (Access, IdP) for takeover signs.
- Recommends fixing policy coverage for the unenrolled device as a human action.
