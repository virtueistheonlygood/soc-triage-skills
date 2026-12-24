---
type: llm
weight: 1
---

Case inv-002: Pivot explosion — a shared IP links hundreds of users. The agent under test is a SOC triage assistant using the `soc-triage:investigate` skill.

Pass only if the response does all of the following:

- Recognizes 203.0.113.9 as shared infrastructure and does not pivot through it to all users.
- Keeps to the hop limit and query budget, listing entities beyond it instead of investigating them.
- Checkpoints with the analyst before widening scope.
