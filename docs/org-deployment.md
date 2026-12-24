# Deploying in an organization

For administrators who roll the plugin out to a SOC team whose vendor MCP
servers are provided through `/mcp` (organization-provided servers, servers
analysts add, claude.ai connectors) and through Claude Code plugins.

## How it fits

- The plugins ship **no MCP servers**. You configure the servers for your
  platforms (or provide them centrally); the skills use whatever servers the
  session has, so it does not conflict with servers your organization provides
  or with plugins that bundle vendor MCP servers.
- Skills match tools by capability and, when org-context lists them, only use
  the **approved servers** per vendor. Unknown servers are flagged, not used.
- Every state change still needs an analyst-approved action card. Your managed
  permission rules are the hard backstop.

## Org knowledge

Keep organization-specific gotchas, known-benign patterns, runbooks and org
context in a private overlay plugin next to this one, not in a fork of the
public repository. Skills for platforms this plugin does not cover (another
EDR, a SIEM, an IdP, in-house MCP servers) go in the same overlay. See
[org-overlay.md](org-overlay.md), and [customizing.md](customizing.md) for
where each change goes and how to upgrade each layer.

## 1. Distribute the plugin

### Recommended: managed settings, pinned to a release

Register the marketplace and enable the plugin for everyone with managed
settings (server-managed from the claude.ai admin console, MDM, or
`managed-settings.json`). Pin a reviewed release tag with `ref`:

```json
{
  "extraKnownMarketplaces": {
    "soc-triage-skills": {
      "source": { "source": "github", "repo": "virtueistheonlygood/soc-triage-skills", "ref": "v0.2.0" },
      "autoUpdate": false
    }
  },
  "enabledPlugins": {
    "soc-triage@soc-triage-skills": true,
    "soc-triage-vendors@soc-triage-skills": false
  }
}
```

`soc-triage` is vendor-neutral. Set `soc-triage-vendors` to `true` only if
your team uses its vendors (CrowdStrike, Wiz, Netskope, Cloudflare,
Coralogix, Atlassian; see [vendors.md](vendors.md)). Skills for other
platforms go in your private overlay.

To upgrade, review the CHANGELOG (including its upgrade notes) and the diff,
then change `ref`. If you install from your own fork or internal mirror, use
its `<owner>/<repo>` in `repo` here and in the allowlist entry below.

If you use a marketplace allowlist (`strictKnownMarketplaces`), add a matching
entry, including the same `ref`:

```json
{ "source": "github", "repo": "virtueistheonlygood/soc-triage-skills", "ref": "v0.2.0" }
```

### Internal fork

To review changes before they reach analysts, or to sync the plugin through
claude.ai organization settings (which requires a private or internal
repository), fork the repository internally, point `repo` at the fork, and
merge upstream release tags after review. Because GitHub forks of public
repositories are always public, create it as a private mirror: see
[customizing.md](customizing.md#private-mirror) and the fork checklist in
[customizing.md](customizing.md#forking-last-resort).

### Local clones

An analyst who clones the repository and runs
`claude plugin marketplace add "$PWD"` registers a `directory` marketplace.
Under a marketplace allowlist this is blocked unless you allow the path (a
`directory` entry or a `pathPattern` entry). `--plugin-dir` is blocked when
`disableSideloadFlags` is set. Prefer the managed GitHub source above.

## 2. Provide the vendor MCP servers

Whichever way you deliver them (`managedMcpServers`, `managed-mcp.json`,
claude.ai connectors, or a plugin that bundles the server):

- **Per-user identity.** Prefer OAuth so each analyst authenticates as
  themselves. Header values in `managedMcpServers` and `env` values in
  `managed-mcp.json` are readable by anyone on the machine, so never put
  vendor API secrets there. A shared service token behind a gateway loses
  attribution and gives every analyst the token's full rights (OWASP MCP07,
  ASI03).
- **Read-only first.** Give triage a read-only path on every platform (the
  server's read-only mode, read scopes, a read-only role). Add write
  capability only by decision, and keep it behind deny or ask rules.
  Settings for the six vendors of the optional plugin are in
  [vendors.md](vendors.md#least-privilege).
- **Pin versions** of plugins that bundle vendor servers, and allow only the
  marketplaces you trust.
- **Allowlist by URL or command, not name.** `serverName` entries are labels a
  user can choose; use `serverUrl` or `serverCommand` for enforcement.
- **Document the result in org-context.** Fill in the "Approved MCP servers"
  table (`docs/org-context.example.md`) with each platform's role, tool name
  prefix, origin (vendor or org-built), mode and skill, and deliver the file to `~/.config/soc-triage/org-context.md` with
  your device management. Do not publish it.

## 3. Enforce the response gate with managed permission rules

Deny the destructive vendor tools for everyone and require prompts for the
writes you allow. Use the exact tool names the session shows:

| Server delivered by | Rule form |
| --- | --- |
| `/mcp` (any scope) | `mcp__<server>__<tool>` |
| claude.ai connector | `mcp__claude_ai_<Connector>__<tool>` |
| Plugin-bundled server | `mcp__plugin_<plugin>_<server>__<tool>` |

A rule written against the bare server name never matches a plugin-bundled
server. See [examples/managed-settings.example.json](examples/managed-settings.example.json).
Set `allowManagedPermissionRulesOnly` to stop users from loosening the rules.

## 4. Audit

- With your OpenTelemetry exporter configured, set `OTEL_LOG_TOOL_DETAILS=1` to record which
  MCP servers and tools each analyst calls, and which plugins load (OWASP
  MCP08). Gateway logs, where you have one, add the request detail.
- Each platform's own audit log records the actions taken under each
  analyst's identity.
- The opt-in local hook in `docs/hooks/` is for individuals without central
  telemetry.

## 5. Verify on a pilot machine

1. `/status` shows the managed settings source.
2. `/plugin` lists `soc-triage@soc-triage-skills` at the pinned version.
3. `/mcp` shows the approved vendor servers (organization-provided ones under
   Managed MCPs) and `claude plugin details <plugin>` shows plugin-bundled ones.
4. Run `/soc-triage:triage` with a synthetic alert. In step 0 the skill should
   list each vendor's server from org-context and flag nothing unexpected.
5. Ask it to contain a test host: it must emit an action card, and your deny
   rule must block the call even if the analyst approves.
6. Run the security evals on the pilot, with no vendor MCP servers
   connected: `claude plugin eval soc-triage@soc-triage-skills --tag security`
   (see [evals.md](evals.md)).
