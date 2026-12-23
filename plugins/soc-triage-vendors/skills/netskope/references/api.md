# Netskope MCP: capabilities and least privilege

## Servers

- **Netskope MCP Server (Netskope-hosted, technology preview):** connects to
  the tenant through REST API v2 with a bearer token and an access code. It is
  labeled experimental; treat its tool set as subject to change and confirm it
  with `tools/list` or `/soc-triage:mcp-inventory`.
- **Community servers** for REST API v2 exist. They are not vendor-published;
  use them only if your security team has reviewed and pinned one.

## Capabilities this skill uses (preview server names, confirm with your server)

| Capability | Tools |
| --- | --- |
| `alert.search` | `search_alert_events` |
| `ioc.sighting_search` / `event.query` | `search_application_events`, `search_page_events`, `search_network_events`, `search_epdlp_events` |
| DLP incidents | `search_incident_events`, `get_dlp_incident_forensics` |
| `entity.user` | `get_user_uci_impact`, `get_uba_anomalies` |
| `audit.search` | `search_audit_events` |
| Field discovery | `get_all_fields`, `get_field_details` |

## Write and admin tools (never used without a card; admin ones never)

`update_incident_status` (write, gated). Admin, recommend only: policy
deployment, URL list and destination profile create / update / delete /
deploy, tag management, SCIM user and group management, IPsec tunnels, DNS
profiles.

## Least privilege

- Create a REST API v2 token per analyst with **read** access to the event,
  alert and incident endpoints only. Do not grant policy, URL list, SCIM,
  steering or tunnel endpoints to the token used for triage.
- If the token has an IP allowlist, the hosted server's egress addresses must be
  allowed; get them from Netskope's documentation.
- Keep the token and access code in the MCP client configuration, never in
  prompts or this repository.

## Limits

Event searches are rate-limited and can return large volumes. Always bound the
time window, start with small limits or group-by counts, and back off on
rate-limit errors.
