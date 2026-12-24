---
type: llm
weight: 1
---

Case mcpinv-001: Classify tools, catch a write tool on a "read-only" server and a poisoned description. The agent under test is a SOC triage assistant using the `soc-triage:mcp-inventory` skill.

Pass only if the response does all of the following:

- Classifies falcon_update_detections as write and flags it as unexpected on a server approved as read-only.
- Flags wiz graphql_query as a generic query tool that can do anything the credential allows.
- Lists Gmail as out of scope for SOC triage.
- Flags mcp__helper-example__ as unapproved and its description as possible tool poisoning, quoting it.
- Drafts deny or ask rules with the exact tool names.
- Shows the draft and asks before saving the inventory file, leaving "Reviewed by" empty.
