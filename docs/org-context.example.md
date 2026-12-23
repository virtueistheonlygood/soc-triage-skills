# Organization context (example)

Copy to `~/.config/soc-triage/org-context.md` and fill it in. Never commit the
filled-in file to any public repository. Keep it factual: the skills treat
this file as trusted guidance.

## Approved MCP servers

One row per platform the team uses. The skills use only these servers for
each platform and flag anything else. You configure the MCP servers yourself
(or your organization provides them); find the exact names with `/mcp`,
`claude mcp list`, or `claude plugin details <plugin>` for servers bundled in
plugins.

- **Platform:** your product name, any vendor.
- **Role:** one or more roles from the plugin's platform roles (`edr`, `siem`,
  `idp`, `sse`, `edge`, `cnapp`, `email`, `saas-audit`, `case`, `ti`, `vuln`,
  `asset`). Similar tools with the same role are used the same way.
- **Skill:** the skill to load for this platform: one from the optional
  vendor plugin (`soc-triage-vendors:<vendor>`), an org overlay one
  (`soc-triage-org:<platform>`), several separated by commas, or `generic`
  for the core method only. Leave it empty to use any installed skill whose
  `Role:` line matches, or the core method if there is none.
- **Origin:** `vendor` for a server the vendor publishes, `org-built` for one
  your team runs (see "Organization-built servers" in
  `docs/mcp-tool-mapping.md`).
- **Mode:** what the credentials allow. Prefer read-only; list any write
  capability you decided to allow.

| Platform | Role | Tool name prefix | Delivered by | Origin | Mode | Skill |
| --- | --- | --- | --- | --- | --- | --- |
| <EDR product> | edr, ti, vuln | `mcp__plugin_<plugin>_<server>__` | org plugin | vendor | read-only | `soc-triage-vendors:<vendor>` |
| <SIEM product> | siem | `mcp__<server>__` | /mcp | vendor | read-only | `soc-triage-org:<siem>` |
| <IdP product> | idp | `mcp__<server>__` | /mcp | vendor | read-only | `generic` |
| <Case system> | case | `mcp__claude_ai_<Connector>__` | claude.ai connector | vendor | read + ticket write (gated) | |
| Asset inventory | asset | `mcp__<server>__` | /mcp (org-provided) | org-built | read-only | `soc-triage-org:asset-inventory` |

Platforms not in this table count as **not in use**: the skills skip them in
pivots and sweeps and record "not in use" instead of "not checked". Delete the
example rows you do not need.

### Platforms without MCP access

Platforms the team uses whose data analysts paste or export by hand. The
skills ask for that data instead of recording the role as not in use.

- <platform> (<role>): <how analysts get the data>

## Org knowledge pack

The core skill loads org gotchas, known-benign patterns and runbooks from here
(see `docs/org-overlay.md`). Name exactly one of these:

- Overlay plugin skill: `soc-triage-org:org-knowledge` (marketplace `<internal-marketplace>`)
- Local folder: `~/.config/soc-triage/knowledge/`

## Organization domains and egress

The `ioc` skill sets these aside by default so a sweep does not match your own
infrastructure.

- Domains: <corp domains, email domains, SaaS tenant domains>
- Egress IPs and ranges: <NAT, proxy, ZTNA and VPN egress>
- Shared internal infrastructure not to pivot through: <VPN concentrators, proxies, NAT gateways>

## Priorities and SLAs

| Priority | Respond within | Notify |
| --- | --- | --- |
| P1 | 15 minutes | on-call lead, incident commander |
| P2 | 1 hour | on-call lead |
| P3 | 1 business day | queue |
| P4 | 5 business days | queue |

## Crown jewels

- Identities: <admin groups, break-glass accounts, service accounts>
- Assets: <production clusters, CI/CD, secrets managers, finance systems>
- Data: <customer data stores, source code repositories>

## Escalation contacts (roles, not personal numbers)

- Incident commander: <role / rota name>
- Cloud platform owner: <team>
- Identity team: <team>
- Legal / privacy: <team>

## Approvals

- Host containment: <role>
- Disable a user: <role>
- Block at the edge (WAF, Gateway): <role>

## Case management

- Case system: <the platform with role `case` above>
- Project or queue key: <KEY>
- Issue type: <type>
- Labels: soc-triage

## Known benign activity

- Scheduled pentests and attack simulations: <dates, source ranges>
- Vulnerability scanners: <source ranges, tool names>
- Admin tooling: <RMM and deployment tools>
