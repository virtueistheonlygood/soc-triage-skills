# CrowdStrike MCP: capabilities and least privilege

## Servers

CrowdStrike publishes two MCP servers:

- **CrowdStrike MCP**: hosted inside the Falcon platform, signs in with Falcon
  roles. CrowdStrike states new features ship here. Tools may be discovered
  through search and execute meta-tools rather than listed individually.
- **falcon-mcp**: open source (`github.com/CrowdStrike/falcon-mcp`), run
  locally with an API client. In maintenance mode (security and dependency
  fixes only). Useful for clouds or modules the hosted server does not cover.

Verify the source before connecting either, see `docs/mcp-tool-mapping.md`.

## Capabilities this skill uses

| Capability | falcon-mcp examples (confirm with your server's tool list) |
| --- | --- |
| Search alerts by FQL | `falcon_search_detections` |
| Alert details by ID | `falcon_get_detection_details` |
| Aggregate alerts | `falcon_aggregate_detections` |
| Search and read hosts | `falcon_search_hosts`, `falcon_get_host_details` |
| Identity entity investigation | Identity Protection module tools |
| Threat intel on actors and indicators | Intel module tools |
| Event search (CQL) | NGSIEM module tools |
| Read-only RTR triage | `falcon_execute_rtr_read_only_command` |
| Vulnerabilities on a host | Spotlight module tools |

State-changing tools also exist (for example updating alerts, host group and
tag management, IOC create and remove, exclusions, quarantine release,
policies). This skill never calls them without an approved action card, and
never calls exclusion, IOC-allow, policy or quarantine-release tools at all.

## Least privilege

### falcon-mcp

- Start it with `--read-only` so only read tools are registered.
- Load only the modules triage needs with `--modules`, for example
  Detections, Hosts, Identity Protection, Intel, Spotlight, and NGSIEM if
  used.
- Create a dedicated API client per analyst with READ scopes for those
  modules, for example Alerts: READ, Hosts: READ, the Identity Protection
  READ scopes, the Falcon Intelligence READ scopes, Vulnerabilities: READ.
  Some modules list WRITE scopes (NGSIEM, Real Time Response, Identity
  Protection GraphQL); add one only after confirming in the falcon-mcp module
  docs that the read workflow you need requires it.
- Do not expose its HTTP transport beyond localhost. If you must, set an API
  key; without one, anyone who can reach the port can use your credentials.
- Keep the client secret out of the repository and out of shell history.

### Hosted CrowdStrike MCP

- Assign analysts a read-only MCP role unless the team has decided the agent
  may propose response actions.
- Response permissions, if granted, still go through the response gate and
  your Claude Code deny rules.

## Rate limits and errors

Falcon APIs rate-limit per API client. On a 429 or rate-limit error, stop,
report it, and wait before one retry. Do not loop.
