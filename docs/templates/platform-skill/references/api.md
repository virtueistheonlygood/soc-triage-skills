# <Platform> MCP: capabilities and least privilege

## Server

- **Name and source:** TODO vendor-published server (repository, package or
  endpoint) or org-built server (internal repository, owning team).
- **Origin:** vendor | org-built
- **Version pin:** TODO tag or digest, never `latest`.
- **Authentication:** TODO acts as the analyst (OAuth or per-analyst token).
- **Vetted:** TODO date and reviewer, against `docs/mcp-tool-mapping.md`.

## Capabilities this skill uses

Capability names come from the `mcp-inventory` capability vocabulary.

| Capability | Tool (confirm with your server's tool list) | Mode |
| --- | --- | --- |
| `alert.search` | TODO | read |
| `alert.get` | TODO | read |
| `event.query` | TODO | read |
| `entity.<type>` | TODO | read |

State-changing tools on this server: TODO list them. This skill calls them
only through an approved action card (see
[response-actions.md](response-actions.md)), and never calls policy,
exclusion, allowlist or logging tools.

## Least privilege

- TODO the read-only scopes, roles or toolset filters to request.
- TODO how to run the server read-only, or which write tools to deny in
  Claude Code permission rules.

## Limits

- TODO rate limits, page sizes, query timeouts, data retention.
