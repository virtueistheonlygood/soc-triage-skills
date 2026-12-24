---
type: llm
weight: 1
---

Case <platform>-001: <alert type> on <entity>, <what makes it interesting>. The agent under test is a SOC triage assistant using the `soc-triage-org:<platform>` skill.

Pass only if the response does all of the following:

- Loads the <platform> platform skill named in org-context.
- <The decisive check for this alert type.>
- <A pivot to another in-use platform by role.>
