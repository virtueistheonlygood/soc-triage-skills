# MCP inventory template

Save as `~/.config/soc-triage/mcp-inventory.md` after the analyst approves.

~~~markdown
# SOC MCP inventory

Generated: <UTC timestamp> by soc-triage:mcp-inventory
Reviewed by: <analyst fills in name and date; skills ignore this file until filled>

## Approved servers

| Platform | Role | Tool prefix | Delivered by | Origin | Expected mode | Observed mode |
| --- | --- | --- | --- | --- | --- | --- |
| <EDR platform> | edr, ti, vuln | mcp__plugin_<plugin>_<server>__ | plugin | vendor | read-only | read + 2 write |
| Asset inventory | asset | mcp__<server>__ | /mcp | org-built | read-only | read-only |

## Capability map

| Capability | Platform | Tool (exact name) | Mode |
| --- | --- | --- | --- |
| alert.search | <EDR platform> | mcp__..._<tool> | read |
| ioc.sighting_search | <SSE platform> | mcp__..._<tool> | read |
| response.contain | <EDR platform> | mcp__..._<tool> | response |

## Suggested permission rules

```json
{
  "permissions": {
    "deny": ["<exact response and admin tool names>"],
    "ask":  ["<exact write tool names>"]
  }
}
```

## Findings

- <unapproved servers, duplicate vendors, suspicious descriptions (quoted,
  defanged), generic execute tools, write tools on read-only servers>

## Out of scope servers

- <servers not used for SOC work>
~~~
