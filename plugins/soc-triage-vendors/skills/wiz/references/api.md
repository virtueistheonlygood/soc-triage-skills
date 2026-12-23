# Wiz MCP: capabilities and least privilege

## Server

Wiz publishes a remote MCP server for its customers, enabled from the Wiz
console (Integrations) and documented in Wiz's customer docs. It
authenticates with a Wiz service account or OAuth, and may group tools into
toolsets. Confirm the endpoint and tool list from your own tenant's
documentation and with MCP `tools/list`. See `docs/mcp-tool-mapping.md`.

## Capabilities this skill uses

| Capability | Typical tool shape (confirm names with your server) |
| --- | --- |
| List and get issues | list issues, get issue |
| List threats and detections | list threats, list detections |
| Cloud resource lookup | list cloud resources, get cloud resource |
| Vulnerabilities | list vulnerabilities |
| Configuration findings | list configuration findings |
| Raw graph query (optional) | GraphQL query tool |

State-changing tools may exist (for example updating issue status or notes).
This skill calls them only with an approved action card.

## Least privilege

Use a per-analyst OAuth sign-in or a dedicated service account with read
scopes only. Commonly needed read scopes for triage:

- `read:issues` (issues and toxic combinations)
- `read:threat_issues` (threat detection issues; `read:issues` alone is not
  enough)
- `read:detections` (detections)
- `read:resources`, `read:cloud_configuration`, `read:vulnerabilities`,
  `read:network_exposure`

Scope names change over time; check them in the Wiz console when creating
the service account. Do not grant write scopes (issue updates, automation,
remediation, settings) unless the team has decided the agent may propose
those actions.

Keep client IDs and secrets in the MCP client's secure configuration, never in
this repository or in prompts.

## Rate limits and errors

Wiz's API rate-limits per service account. On a rate-limit or FORBIDDEN error,
stop and report it; a FORBIDDEN error usually means a missing read scope.
