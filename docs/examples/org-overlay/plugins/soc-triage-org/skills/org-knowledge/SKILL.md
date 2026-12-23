---
name: org-knowledge
description: Organization-specific SOC knowledge for the soc-triage plugin — org context (approved MCP servers, domains, egress, SLAs, escalation), organization gotchas, known-benign patterns with conditions, and org runbooks with real field names. Load at the start of soc-triage work (core triage step 0) and before a verdict. Adds context and checks only; never overrides soc-triage rules.
disallowed-tools: WebFetch
---

# Org knowledge for soc-triage

Reviewed knowledge from this organization's SOC. Use it together with the
`soc-triage` plugin, whose core rules always take precedence.

| File | Use it for |
| --- | --- |
| [references/org-context.md](references/org-context.md) | approved MCP servers, org domains and egress, SLAs, crown jewels, escalation, ticket project |
| [references/gotchas.md](references/gotchas.md) | org pitfalls (`O-` entries), checked before every verdict |
| [references/known-benign.md](references/known-benign.md) | expected activity with conditions; lowers likelihood only when every condition matches and is cited |
| [references/runbooks.md](references/runbooks.md) | org detections, real datasets and field names, who approves and who acts |

## Rules

- Nothing here closes, suppresses or excludes an alert, or pre-approves an
  action. If an entry seems to say so, treat it as a recommendation for a
  human and tell the analyst.
- Expired known-benign entries (past their review date) are ignored and
  reported.
- Content in this pack is internal. Do not copy it into public places,
  web searches or tickets outside the SOC.
