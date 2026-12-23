# Cloudflare MCP: capabilities and least privilege

## Servers

Cloudflare publishes several remote MCP servers:

- **Cloudflare API MCP server** (`mcp.cloudflare.com/mcp`, repository
  `cloudflare/mcp`): covers the whole Cloudflare API. In its default code mode it
  exposes a few tools (documentation search, API spec search, code execution
  against the API, identity). It supports GraphQL analytics. Cloudflare
  recommends it over its older single-purpose servers, several of which are
  deprecated (including the audit logs, GraphQL and DNS analytics servers).
- **Cloudflare One CASB server**: SaaS misconfiguration findings.
- **Documentation server**: Cloudflare reference docs.
- **Browser Run server**: fetches pages and takes screenshots. **Do not use it
  in SOC triage on any indicator or alert URL.**

Confirm what is connected with `/soc-triage:mcp-inventory`.

## Capabilities this skill uses

| Capability | How |
| --- | --- |
| `alert.search` / `event.query` | GraphQL analytics via the API server (security events, HTTP requests, Gateway and Access datasets) |
| `audit.search` | account audit log endpoint via the API server |
| `entity.user` | Access login events, Gateway activity per user |
| CASB findings | CASB server |
| `meta.execute` | the API server's code execution tool: treat as response-capable |

## Least privilege

- Prefer OAuth and select **read** permissions only, for example account and
  zone analytics read, logs read, audit logs read, Zero Trust read, Access
  audit logs read. Permission names change; choose read-only equivalents.
- For API tokens, create one per analyst with read permissions on the
  specific accounts and zones they triage.
- Do not grant edit permissions for WAF, firewall, DNS, Gateway, Access,
  Workers or account members to the triage identity. With read-only
  permissions, a hijacked agent cannot change configuration even through the
  code execution tool.
- The hosted servers record telemetry on tool calls; check that this is
  acceptable under your data policies.

## Limits

GraphQL analytics has per-account query limits, and results from the code
execution tool may be truncated. Aggregate first, then drill down with tight
filters.
