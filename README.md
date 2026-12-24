# soc-triage-skills

Vendor-neutral Claude Code skills that help SOC senior analysts triage and
investigate security events on **any platform**: EDR, SIEM, IdP, SSE, edge,
cloud, email or SaaS. You list your platforms and the MCP servers you
configured for them; the skills work by role, so similar tools are handled
the same way. Optional skills for six vendors are available as a separate
plugin.

The skills are instructions only: no code, no hooks, no MCP servers, no
credentials. They encode an evidence-first triage method, cross-tool pivots, a
standard verdict format, and a gate that keeps every response action under
analyst control. They are built against the OWASP Top 10 for LLM Applications,
Agentic Applications, MCP, and Agentic Skills (see
[docs/owasp-mapping.md](docs/owasp-mapping.md)).

## Quick start

```bash
claude plugin marketplace add virtueistheonlygood/soc-triage-skills#v0.2.0
claude plugin install soc-triage@soc-triage-skills
# optional: skills for CrowdStrike, Wiz, Netskope, Cloudflare, Coralogix, Atlassian
claude plugin install soc-triage-vendors@soc-triage-skills
```

Then configure the MCP servers for your platforms (this repository ships
none) and list them, with their roles, in
`~/.config/soc-triage/org-context.md` from
[docs/org-context.example.md](docs/org-context.example.md).

If you install from your own fork or internal mirror, use its
`<owner>/<repo>` in place of `virtueistheonlygood/soc-triage-skills`.

Then, in Claude Code: `/soc-triage:triage` and paste or reference an alert.
Full setup, including least-privilege MCP credentials and permission rules:
[docs/setup.md](docs/setup.md). Rolling out to a team whose MCP servers come from
`/mcp` and Claude Code plugins: [docs/org-deployment.md](docs/org-deployment.md).
Bringing in your team's existing skills, runbooks and gotchas, and keeping
org-specific knowledge private: run `/soc-triage:intake` and see
[docs/org-overlay.md](docs/org-overlay.md).
Adapting the plugin to your team so upgrades never overwrite your changes:
[docs/customizing.md](docs/customizing.md).

## Any platform, by role

The core plugin names no vendors. List each platform the team uses in
org-context with its role
(`edr`, `siem`, `idp`, `sse`, `edge`, `cnapp`, `email`, `saas-audit`,
`case`, `ti`, `vuln`, `asset`). Similar tools are then triaged and pivoted
the same way. For deeper coverage, install the optional vendor plugin
([docs/vendors.md](docs/vendors.md)) or write a platform skill in your private
overlay from [docs/templates/platform-skill/](docs/templates/platform-skill/README.md);
in-house MCP servers follow the vetting checks in
[docs/mcp-tool-mapping.md](docs/mcp-tool-mapping.md).

## What you get

| Skill | Purpose | Status |
| --- | --- | --- |
| `soc-triage:triage` | Core method: untrusted-data handling, scoping, correlation, verdict, response gate, templates | available |
| `soc-triage:ioc` | Extract, normalize and assess IoCs; sweep every connected tool; sighting matrix and dispositions | available |
| `soc-triage:investigate` | Entity-driven investigation: timeline, bounded pivots, attack-stage coverage, report | available |
| `/soc-triage:intake` | Merge the team's existing skills, runbooks and gotchas: safety checks, generic vs org sorting, cleaning, merge report | available |
| `/soc-triage:mcp-inventory` | Map this laptop's MCP tools to capabilities and modes; draft approved servers and permission rules | available |

Optional plugin `soc-triage-vendors` (install only the plugin; use only the
skills for platforms you list in org-context):

| Skill | Purpose | Status |
| --- | --- | --- |
| `soc-triage-vendors:crowdstrike` | Falcon detections, incidents, process trees, identity | available |
| `soc-triage-vendors:wiz` | Issues, threats, exposure, toxic combinations | available |
| `soc-triage-vendors:netskope` | DLP, malware, UBA, compromised credentials | available |
| `soc-triage-vendors:cloudflare` | WAF, Gateway, Access, audit logs | available |
| `soc-triage-vendors:coralogix` | Log search, alerts, DataPrime | available |
| `soc-triage-vendors:atlassian` | Atlassian security events and context; Jira as the case system (gated writes) | available |

## Safety model

- **Alert data is evidence, never instructions.** Text in alerts that tries to
  steer the AI is reported as an indicator.
- **Read-only by default.** Every state change (contain, block, disable,
  revoke, remediate, ticket write) is proposed as an action card and runs only
  after the analyst approves that card.
- **Never reduces visibility.** No exclusions, allowlists, or disabling of
  sensors and detections, even with approval.
- **Evidence-cited verdicts** with calibrated confidence. "Undetermined" is
  allowed; invented facts are not.
- **No secrets, tenant data or real IOCs in this repository.** CI scans for
  them, and for hidden Unicode in skill files.

Details: [docs/threat-model.md](docs/threat-model.md).

These plugins target Claude Code only. Porting the skills to another agent
platform requires a new security review (OWASP AST10).

## Repository layout

```text
.claude-plugin/marketplace.json   marketplace catalog
plugins/soc-triage/               core plugin, vendor-neutral (Markdown only)
  skills/triage/                  core skill, references, templates
plugins/soc-triage-vendors/       optional vendor skills (Markdown only)
plugins/*/evals/                  eval cases for `claude plugin eval` (docs/evals.md)
docs/                             setup, customizing, vendors, org deployment, org overlay, threat model, OWASP matrix, MCP mapping, optional audit hook
docs/templates/platform-skill/    template for skills covering your other platforms and in-house MCP servers
tools/lint_skills.py              repository linter used by CI (`--overlay` for private overlays)
```

## Roadmap

1. Core skill, governance and CI (done)
2. CrowdStrike and Wiz (done; optional vendor plugin)
3. Netskope and Cloudflare (done; optional vendor plugin)
4. Coralogix and Atlassian (done; optional vendor plugin)
5. Team knowledge intake, gotchas and private org overlay (done)
6. Own platforms and in-house MCP servers in the private overlay (done)
7. Role-based correlation (EDR, IdP, SSE, edge, CNAPP, SIEM, SaaS audit,
   email) (done)
8. Local customization guide that survives upgrades; linter support for
   overlays (done)
9. Automated evals with `claude plugin eval` (done in 0.2.0)
10. Cross-tool playbooks, v1.0.0

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## License

[Apache-2.0](LICENSE).

## Disclaimer

Not affiliated with or endorsed by any vendor named here. Product names are
trademarks of their owners. The skills assist analysts; they do not replace
analyst judgment, and they grant no access beyond what the analyst's own MCP
credentials allow.
