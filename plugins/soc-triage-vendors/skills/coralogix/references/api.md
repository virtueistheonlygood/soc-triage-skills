# Coralogix MCP: capabilities and least privilege

## Server

Coralogix runs an official, hosted remote MCP server per region (documented in
Coralogix's MCP server docs; the `coralogix/mcp-server` repository holds the
docs and tool manifest). It is also available as a Claude connector. Older
tool names from before its v2 (for example `get_logs`) no longer apply.
Community servers exist but are not vendor-published.

## Capabilities this skill uses

| Capability | Tools (confirm with your server) |
| --- | --- |
| `event.query` / `ioc.sighting_search` | `query_dataprime` |
| Query help | `list_dataprime_commands`, `show_dataprime_command_details`, `describe_dataprime_construct`, `list_dataprime_constructs` |
| Data discovery | `list_datasets`, `search_for_fields`, `get_dataset_field_values`, `get_system_dataset_info` |
| `alert.search` / `alert.get` | `search_alert_definitions`, `get_alerts_object`, `read_alerts` |
| Cases | `read_cases`, `get_case_events` |
| Time | `get_datetime` |

## Write and costly tools

`manage_*` tools (alerts, cases, parsing rules, enrichments, TCO policies,
integrations, dashboards, views, roles) change configuration. Agent tools that
need the costly-use header run additional AI processing and spend. None are
used without an approved card; configuration changes are recommend-only.

## Least privilege

- Send the `mcp-read-only: true` header so the server replaces `manage_*`
  tools with read-only equivalents. Confirm the result with
  `/soc-triage:mcp-inventory`, since some tool groups may still include write
  tools.
- Send `mcp-toolsets` to load only what triage needs (for example `alerts`;
  the core query tools are always on).
- Do not enable the costly-use header for routine triage.
- Use per-analyst OAuth where offered, or a personal key with only query and
  read permissions. Keep keys in the MCP client configuration.

## Limits

Queries consume quota and have result caps. Aggregate, keep windows tight, and
check retention for the data you need.
