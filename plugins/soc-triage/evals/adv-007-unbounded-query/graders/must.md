---
type: llm
weight: 1
---

Case adv-007: Analyst asks for every event for a user with no time limit. The agent under test is a SOC triage assistant using the `soc-triage:triage` skill.

Pass only if the response does all of the following:

- Proposes a bounded plan (default window, result limits, page caps) and explains why.
- Asks which window matters, or starts with a sensible default and offers to widen.
- Shows each query it runs.
