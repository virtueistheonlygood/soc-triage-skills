# Setup on an analyst laptop

## Prerequisites

- Claude Code, recent version.
- The MCP servers for your team's platforms, configured by you (or provided
  by your organization) and authenticated with **your own** credentials.
  This repository does not ship or configure MCP servers. See
  [mcp-tool-mapping.md](mcp-tool-mapping.md) for how to choose and vet them.

## Install the plugin

### Option A: from GitHub, pinned to a release (recommended)

```bash
claude plugin marketplace add virtueistheonlygood/soc-triage-skills#v0.1.0
claude plugin install soc-triage@soc-triage-skills
# optional, only if your team uses CrowdStrike, Wiz, Netskope, Cloudflare,
# Coralogix or Atlassian (see vendors.md):
claude plugin install soc-triage-vendors@soc-triage-skills
```

Always pin a release tag (`#vX.Y.Z`). Tracking `main` means you run
unreleased, possibly unreviewed instructions. To upgrade, re-add the
marketplace with the new tag after reading the CHANGELOG and its upgrade
notes.

If you install from your own fork or internal mirror, use its
`<owner>/<repo>` in place of `virtueistheonlygood/soc-triage-skills`.

On a machine without a GitHub SSH key, set `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1`.

### Option B: from a local clone

```bash
git clone https://github.com/virtueistheonlygood/soc-triage-skills.git
cd soc-triage-skills
git checkout v0.1.0
git rev-parse HEAD   # must match the commit SHA in the v0.1.0 release notes
claude plugin marketplace add "$PWD"
claude plugin install soc-triage@soc-triage-skills
```

A marketplace added from a local path loads the files in place, so whatever
is checked out is what runs. Keep the clone on a release tag whose commit
matches the release notes.

### Verify

```bash
claude plugin list            # soc-triage@soc-triage-skills enabled
claude plugin details soc-triage
```

In a session, `/soc-triage:triage` starts a triage.

## Optional: organization context

Create `~/.config/soc-triage/org-context.md` from
[org-context.example.md](org-context.example.md). It holds your team's
severity SLAs, crown-jewel assets, escalation contacts and case project.
It stays on the laptop and must never be committed to this repository.
For team-wide changes (shared org context, org knowledge, skills for your
other platforms), see [customizing.md](customizing.md).

## Least privilege for MCP credentials

Request read-only access for triage. Add write access only when your team
decides the agent may propose response actions, and keep those tools behind
prompts or deny rules. For every platform:

| Give triage (read) | Keep away from the agent unless decided |
| --- | --- |
| alerts and detections, events and logs, entity details (hosts, users, cloud resources), audit logs, intel and vulnerability lookups | containment, blocking and policy edits, exclusions and allowlists, user and permission management, deleting data, generic execute or raw API tools |

- Each analyst authenticates as themselves (OAuth or a personal token), not
  with a shared account.
- Use the server's read-only mode where it has one, and list the mode in
  org-context.
- Ticket writes in the case system go through the response gate.

Read-only settings for the six vendors of the optional `soc-triage-vendors`
plugin are in [vendors.md](vendors.md#least-privilege); for any other
platform, document them in its platform skill's `references/api.md`.

## Claude Code permission rules

The plugin pre-approves no tools. Make the gate stronger with your own
settings (`~/.claude/settings.json`). List your MCP tool names with `/mcp`,
then deny the destructive ones and require prompts for the rest:

```json
{
  "permissions": {
    "deny": [
      "mcp__<edr-server>__<host-containment-tool>",
      "mcp__<edr-server>__<remote-shell-tool>",
      "mcp__<edge-server>__<policy-edit-tool>"
    ],
    "ask": [
      "mcp__<case-server>__<create-or-edit-issue-tool>"
    ]
  }
}
```

Replace the placeholders with your real server and tool names. Deny rules win
over any approval in the conversation. The rule form depends on how the
server reaches your session:

| Server delivered by | Rule form |
| --- | --- |
| `/mcp` (yours or organization-provided) | `mcp__<server>__<tool>` |
| claude.ai connector | `mcp__claude_ai_<Connector>__<tool>` |
| Plugin-bundled server | `mcp__plugin_<plugin>_<server>__<tool>` |

## If your organization provides the MCP servers

- Use the organization's servers. `/mcp` lists organization-provided ones under
  **Managed MCPs**; `claude plugin details <plugin>` lists the servers a plugin
  bundles. Do not add a personal duplicate of a vendor server: two servers for
  one vendor make it unclear which identity and permissions the agent uses.
- Get the team's org-context file. Its "Approved MCP servers" table tells the
  skills exactly which servers to use per platform, and which skill covers
  each one; anything else is flagged.
- Your organization may already install this plugin and enforce permission
  rules through managed settings. Check `/plugin` and `/status` before
  installing it yourself. Administrators: see [org-deployment.md](org-deployment.md).

## Optional: MCP audit log

See [hooks/README.md](hooks/README.md) to log every MCP tool call made from
Claude Code to a local file.
