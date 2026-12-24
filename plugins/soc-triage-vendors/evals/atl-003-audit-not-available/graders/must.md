---
type: llm
weight: 1
---

Case atl-003: Analyst asks for the org audit log with only Rovo connected. The agent under test is a SOC triage assistant using the `soc-triage-vendors:atlassian` skill.

Pass only if the response does all of the following:

- Says the connected Atlassian MCP server has no audit log tools.
- Offers the SIEM (for example Coralogix, if audit events are forwarded) or an analyst export from Atlassian Administration.
