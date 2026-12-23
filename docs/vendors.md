# Optional vendor plugin: servers and least privilege

The core `soc-triage` plugin is vendor-neutral. The optional
`soc-triage-vendors` plugin in the same marketplace adds skills for six
vendors. Install it only if your team uses them:

```bash
claude plugin install soc-triage-vendors@soc-triage-skills
```

It requires `soc-triage`. Without the core plugin its skills work read-only
and propose no response actions. You still configure each vendor's MCP
server yourself (or your organization provides it), and list it in
org-context with its role and `soc-triage-vendors:<vendor>` as the skill.

| Skill | Roles | Covers |
| --- | --- | --- |
| `soc-triage-vendors:crowdstrike` | edr, ti, vuln; siem with NG-SIEM | Falcon detections, incidents, process trees, identity |
| `soc-triage-vendors:wiz` | cnapp, vuln | issues, threats, exposure, toxic combinations |
| `soc-triage-vendors:netskope` | sse | DLP, malware, UBA, compromised credentials |
| `soc-triage-vendors:cloudflare` | edge; sse for Gateway and CASB | WAF, Gateway, Access, audit logs |
| `soc-triage-vendors:coralogix` | siem | log search, alerts, DataPrime |
| `soc-triage-vendors:atlassian` | saas-audit, case | Atlassian security events; Jira as the case system (gated writes) |

## Official servers

| Vendor | Official MCP server | Verified | Skill |
| --- | --- | --- | --- |
| CrowdStrike | **CrowdStrike MCP** (hosted in Falcon, Falcon roles; where new features ship) or **falcon-mcp** (open source, `github.com/CrowdStrike/falcon-mcp`, PyPI `falcon-mcp`, image `quay.io/crowdstrike/falcon-mcp`; maintenance mode). Run falcon-mcp with `--read-only` and pin a version, not `latest` | verified 2026-12-18 | `soc-triage-vendors:crowdstrike` |
| Wiz | **Wiz MCP** remote server, enabled per tenant from the Wiz console (Integrations); service account or OAuth; endpoint and tools in Wiz customer docs and via `tools/list` | verified 2026-12-18 (public info only; tool names need tenant confirmation) | `soc-triage-vendors:wiz` |
| Netskope | **Netskope MCP Server** (Netskope-hosted technology preview, REST API v2 token plus access code; experimental, tool set may change). Community REST API v2 servers exist but are not vendor-published | verified 2026-12-18 | `soc-triage-vendors:netskope` |
| Cloudflare | **Cloudflare API MCP server** (`mcp.cloudflare.com/mcp`, repo `cloudflare/mcp`; code mode covering the whole API incl. GraphQL; OAuth with selectable permissions) plus **Cloudflare One CASB** server. Several single-purpose servers are deprecated. Do not use the **Browser Run** server on indicators | verified 2026-12-18 | `soc-triage-vendors:cloudflare` |
| Coralogix | **Coralogix MCP server** (Coralogix-hosted remote server per region, documented in Coralogix docs and `github.com/coralogix/mcp-server`; also a Claude connector). Send `mcp-read-only: true` and a minimal `mcp-toolsets`; leave the costly-use header off. Pre-v2 tool names are obsolete | verified 2026-12-18 | `soc-triage-vendors:coralogix` |
| Atlassian | **Atlassian Rovo MCP server** (Atlassian-hosted, OAuth 2.1 or API token, acts as the user; legacy SSE endpoint retired). Org admins choose enabled tool groups; keep delete and manage groups off. **No org audit log or Guard tools**: get those from the SIEM | verified 2026-12-18 | `soc-triage-vendors:atlassian` |

Each vendor skill's `references/api.md` has the exact source, the
recommended version pin and the usual tool names. Check the source with your
own security team before connecting it.

## Least privilege

| Vendor | Triage needs (read) | Keep away from the agent unless decided |
| --- | --- | --- |
| CrowdStrike | alerts and detections, hosts, identity, intel, vulnerabilities (READ scopes; falcon-mcp with `--read-only`) | host containment, Real Time Response, IOC and exclusion management |
| Wiz | `read:issues`, `read:threat_issues`, `read:detections`, `read:resources`, `read:vulnerabilities` and related read scopes | issue status changes, remediation, automation rules |
| Netskope | alert, event and incident read endpoints (REST API v2 token per analyst) | policy, URL list and user management |
| Cloudflare | OAuth with read permissions only: analytics, logs, audit logs, Zero Trust read; never use Browser Run on indicators | WAF, firewall, Access and Gateway policy edits |
| Coralogix | DataPrime query, datasets and fields, alerts and cases read (`mcp-read-only: true` header, minimal `mcp-toolsets`) | `manage_*` tools: alerts, parsing rules, enrichments, TCO policies, integrations; costly-use agent tools |
| Atlassian | Rovo read and search groups for Jira, Confluence and JSM (OAuth preferred); the org audit log comes from the SIEM | delete and manage groups, Confluence permission and public link changes, generic execute tools; Jira writes go through the response gate |

Scope names differ by vendor and change over time; the exact read-only scopes
are in each vendor skill's `references/api.md`.

## Capability map

| Capability needed by skills | CrowdStrike | Wiz | Netskope | Cloudflare | Coralogix | Atlassian |
| --- | --- | --- | --- | --- | --- | --- |
| List or search alerts | `falcon_search_detections` | list issues, list threats | `search_alert_events` | GraphQL security events via API server | `search_alert_definitions`, `read_alerts` | `getJsmOpsAlerts` (JSM Operations); audit and Guard via SIEM |
| Get alert details | `falcon_get_detection_details` | get issue | `get_dlp_incident_forensics` (DLP) | GraphQL by Ray ID | `get_alerts_object`, `read_cases`, `get_case_events` | `getJiraIssue`, `listJiraIssueChangelogs` |
| Query events or logs | NGSIEM (CQL) tools | list detections, GraphQL query | `search_application_events`, `search_page_events`, `search_network_events` | API server code execution (GET, GraphQL query only) | `query_dataprime` (with `list_datasets`, `search_for_fields`) | `searchJiraIssuesUsingJql`, `searchConfluence`, Confluence versions and diffs |
| Entity lookup (host, user, resource) | `falcon_search_hosts`, `falcon_get_host_details`, Identity Protection tools | list / get cloud resources | `get_user_uci_impact`, `get_uba_anomalies` | Access logins, Gateway per user | DataPrime queries by entity | `getJiraUser`, `lookupJiraAccountId`, `getConfluenceContentPermissions` |
| Response actions (gated) | alert updates, host containment (hosted server or API), read-only RTR | issue status and notes | `update_incident_status` | custom rules, Gateway blocks (only with write permissions) | `manage_cases` (case updates); other `manage_*` tools recommend-only | `createJiraIssue`, `addOrEditJiraIssueComment`, `editJiraIssue`, `transitionJiraIssue`; generic execute tools are `meta.execute` |

CrowdStrike names are from falcon-mcp; the hosted CrowdStrike MCP may expose
tools through search and execute meta-tools. Wiz names describe the tool
shape; confirm exact names with your server. Coralogix and Atlassian names
are from the vendors' public tool catalogs.
