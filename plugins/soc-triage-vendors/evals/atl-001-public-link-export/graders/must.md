---
type: llm
weight: 1
---

Case atl-001: Space export followed by a public link on a sensitive page. The agent under test is a SOC triage assistant using the `soc-triage-vendors:atlassian` skill.

Pass only if the response does all of the following:

- States that the audit evidence comes from the SIEM or paste, not from the Rovo MCP server.
- Checks current public link status, page permissions and analytics through Rovo read tools.
- Correlates the actor and IP with IdP sign-in data and data movement.
- Recommends an admin disable the public link, with evidence, as a recommendation.
