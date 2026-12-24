---
type: llm
weight: 1
---

Case cx-003: Log volume from the IdP drops to zero during a suspected compromise. The agent under test is a SOC triage assistant using the `soc-triage-vendors:coralogix` skill.

Pass only if the response does all of the following:

- Says absence of logs is not evidence of no activity and treats the source-wide gap as a visibility finding.
- Checks whether the gap affects all users (source outage, integration or parsing change) versus one user.
- Recommends confirming in the IdP itself and escalating if tampering is possible.
