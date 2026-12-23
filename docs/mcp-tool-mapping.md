# MCP servers and tool mapping

Skills do not hard-code MCP tool names, because each analyst names their
servers differently. A skill describes the capability it needs ("list
detections for a host", "run a log query") and Claude matches it to the
tools loaded in the session.

## How servers reach a session

| Delivered by | Tool name form |
| --- | --- |
| `/mcp`: added by the analyst, or provided by the organization (`managedMcpServers`, `managed-mcp.json`) | `mcp__<server>__<tool>` |
| claude.ai connector | `mcp__claude_ai_<Connector>__<tool>` |
| Server bundled in a Claude Code plugin | `mcp__plugin_<plugin>_<server>__<tool>` |

Record your organization's actual prefixes per vendor in the "Approved MCP
servers" table of org-context ([org-context.example.md](org-context.example.md));
the skills then use only those. Administrators: [org-deployment.md](org-deployment.md).

## Approved servers

Use only MCP servers published by the vendor (or by Anthropic for the vendor),
installed from the vendor's official repository, package or remote endpoint,
or servers your organization builds and vets (see "Organization-built
servers" below). Do not use community or forked servers for production
security tools. You configure the servers yourself, or your organization
provides them; this repository ships none.

Notes for the six vendors covered by the optional `soc-triage-vendors`
plugin (official servers, read-only settings, tool names) are in
[vendors.md](vendors.md).

## Any vendor's server

For any platform (an EDR, a SIEM, an IdP, an email security product), the
same rules apply: use the
server the vendor publishes, verify it as below, list it in org-context with
`Origin: vendor`, and cover it with a platform skill or the core method
(see [org-overlay.md](org-overlay.md)).

## Organization-built servers

Some teams run their own MCP servers, for example over a CMDB, an internal
enrichment service, a data lake or a platform whose vendor publishes no
server. Treat these like any security tool integration. Before listing one in
org-context with `Origin: org-built`, check that:

- **It has an owner.** A named team maintains it, fixes vulnerabilities, and
  reviews changes to it by pull request.
- **Its code is reviewed** by someone other than the author, including its
  dependencies, and it is built from a pinned version (tag or digest).
- **It authenticates as the analyst** with the analyst's own permissions,
  not with a shared service account that can see more than the analyst can.
- **It can run read-only.** Write tools are off by default or on a separate
  server that is listed with its own mode.
- **Its tool names and descriptions are reviewed.** Descriptions state what
  the tool does and contain no instructions to the model.
- **It returns data, not instructions.** Free text it relays from other
  systems (tickets, comments, asset notes) is still untrusted data.
- **It bounds its queries.** Time windows, result limits and timeouts are
  enforced on the server side.
- **It logs calls** with the analyst's identity, so the organization can
  audit what the agent queried.

Record the owner and version in the overlay's org context. Re-run
`/soc-triage:mcp-inventory` after every change to the server. An org-built
server that fails these checks is not approved, even if it is useful.

## Verifying a server

- It comes from the vendor's own GitHub organization, package namespace or
  documented remote endpoint.
- The version is pinned (a release tag or digest, not `latest`).
- Its tool list matches what the vendor documents. Unexpected tools, or tool
  descriptions that contain instructions to the model, are a red flag.
- It authenticates as you, with the least privilege your role allows.
