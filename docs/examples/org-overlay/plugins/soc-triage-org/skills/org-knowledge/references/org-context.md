# Org context

Use the same sections as the public `docs/org-context.example.md`: approved
MCP servers, org domains and egress, priorities and SLAs, crown jewels,
escalation, approvals, case management, known benign summary.

## Approved MCP servers

| Platform | Role | Tool name prefix | Delivered by | Origin | Mode | Skill |
| --- | --- | --- | --- | --- | --- | --- |
| CrowdStrike | edr, ti, vuln | `mcp__plugin_<plugin>_<server>__` | org plugin | vendor | read-only | `soc-triage-vendors:crowdstrike` |
| Coralogix | siem | `mcp__<server>__` | /mcp (org-provided) | vendor | read-only | `soc-triage-vendors:coralogix` |
| Asset inventory | asset | `mcp__asset-inventory__` | /mcp (org-provided) | org-built | read-only | `soc-triage-org:asset-inventory` |

Asset inventory server: owner platform engineering, image pinned by digest
`sha256:<digest>`, vetted 2026-12-01.

Not in use: Wiz, Netskope, Cloudflare, Atlassian (no rows above).

## Organization domains and egress

- Domains: corp.example, example.com
- Egress: 198.51.100.0/28 (proxy), 203.0.113.16/28 (VPN)
