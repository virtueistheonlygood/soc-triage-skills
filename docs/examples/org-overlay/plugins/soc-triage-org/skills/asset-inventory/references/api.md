# Asset inventory MCP: capabilities and least privilege

## Server

- **Name and source:** `asset-inventory-mcp`, internal repository
  `platform/asset-inventory-mcp` (example), owned by the platform
  engineering team.
- **Origin:** org-built
- **Version pin:** container image by digest, recorded in org context.
- **Authentication:** OAuth as the analyst through the company IdP; the
  server enforces the analyst's inventory permissions.
- **Vetted:** 2026-12-01 by SOC lead and platform engineering, against
  "Organization-built servers" in the public `docs/mcp-tool-mapping.md`.

## Capabilities this skill uses

| Capability | Tool | Mode |
| --- | --- | --- |
| `entity.asset` | `search_assets` (by hostname, IP, cloud ID, tag; max 50 results) | read |
| `entity.asset` | `get_asset` (by asset ID) | read |
| `entity.asset` | `get_ip_history` (assets that held an IP in a window) | read |

The server also has `update_asset_notes`. It is disabled in the SOC
deployment (`READ_ONLY=true`) and denied in managed permission rules. This
skill never calls it.

## Least privilege

- Analysts get the `inventory:read` role only.
- Managed settings deny `mcp__asset-inventory__update_asset_notes`.

## Limits

- 60 requests per minute per analyst; back off on HTTP 429.
- IP history is kept for 180 days.
