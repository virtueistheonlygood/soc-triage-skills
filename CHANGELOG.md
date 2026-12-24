# Changelog

All notable changes are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

Each release has an **Upgrade notes** section for anything that affects local
customizations: org-context files, the private org overlay, permission rules
or forks. Read it before changing your pinned tag.

## [Unreleased]

## [0.2.0] - 2026-12-23

### Changed

- **Evals use the native `claude plugin eval` format.** The 46 YAML cases
  were converted once to case folders (`prompt.md` plus `graders/must.md` and
  `graders/must-not.md`, both LLM graders) and now live inside the plugin
  they test: `plugins/soc-triage/evals/` (25 cases) and
  `plugins/soc-triage-vendors/evals/` (18 cases). The example overlay and the
  platform-skill template use the same format. Cases allow only the `Skill`
  and `Read` tools, carry tags for category, skill and OWASP IDs, and mark
  cases with simulated MCP tools as `simulated-tools`. Format and how to run:
  `docs/evals.md`.
- The linter's private-IP exception for evals applies to any `evals/` folder.

### Added

- Manual **evals** CI workflow (`workflow_dispatch`, needs an
  `ANTHROPIC_API_KEY` repository secret, never runs on pull requests or
  forks) with plugin, tag, runs, threshold and cost ceiling inputs.
- Threat model and OWASP notes: eval cases, including adversarial prompts,
  ship inside the installed plugins but are never loaded as skills.

### Fixed

- OWASP ASI04 and AST01 rows still claimed signed releases; they now match
  the unsigned, protected-tag release process.

### Upgrade notes

- The top-level `evals/` folder is gone. Run cases with
  `claude plugin eval ./plugins/soc-triage` (or `soc-triage@soc-triage-skills`
  when installed); see `docs/evals.md`.
- Overlays: move platform-skill evals from `evals/<platform>/*.yaml` to
  case folders under `plugins/soc-triage-org/evals/`. The template in
  `docs/templates/platform-skill/evals/` shows the new format, and the
  example overlay plugin is now 0.3.0.
- Pin `v0.2.0` in managed settings and in your overlay CI's `UPSTREAM_REF`.

## [0.1.0] - 2026-12-23

First public release. It combines the earlier unreleased drafts 0.1.0 to
0.7.0.

### Added

- **Core `triage` skill**: untrusted-data handling, response gate with
  per-card analyst approval, never-reduce-visibility rule, evidence-cited
  verdict format, severity matrix, evidence handling, pivot map, MITRE
  ATT&CK mapping, generic methodology, and case-note, Jira, escalation and
  shift-handover templates. Step 0 reads org-context, recognizes the three
  MCP tool name forms (`/mcp`, claude.ai connector, plugin-bundled), uses
  only approved servers per vendor and loads the org knowledge pack.
- **Vendor-neutral core plugin** `soc-triage`: names no vendors, query
  languages or tool names; works with any platform by role through the MCP
  servers each analyst or organization configures.
- **Optional vendor plugin** `soc-triage-vendors` (install only if you use
  these platforms; requires `soc-triage`, and works read-only without it),
  each skill with alert types, a bounded query library, MCP capabilities and
  least-privilege guidance, gated response actions and gotchas:
  - `crowdstrike`: Falcon EPP, Identity Protection, OverWatch, cloud
    workload and NG-SIEM alerts; FQL and CQL; hosted CrowdStrike MCP and
    `falcon-mcp --read-only`.
  - `wiz`: toxic combinations, cloud configuration, vulnerability and
    threat detection issues; Wiz MCP read scopes.
  - `netskope`: DLP, malware, malsite, policy, bypassed warning,
    compromised credential and UBA alerts; JQL; Netskope MCP preview.
  - `cloudflare`: WAF, rate limiting, bots, L7 DDoS, Gateway, Access, CASB
    and audit log; GraphQL; code-mode safety rules for the API MCP server.
  - `coralogix`: data discovery, bounded DataPrime queries, alert
    definitions and log gaps; read-only header and toolset filter.
  - `atlassian`: Atlassian security events with the audit log from the
    SIEM, Rovo read context, and Jira as the case system with gated writes.
- **`ioc` skill**: refang and normalization, set-aside rules, fidelity
  model, cross-tool sweep matrix, sighting matrix, dispositions.
- **`investigate` skill**: entity playbooks, bounded pivot loop with
  checkpoints, attack-stage coverage, read-only subagent guidance,
  investigation report.
- **`mcp-inventory` skill** (analyst-invoked): maps loaded MCP tools to
  vendors, capabilities and modes, flags poisoned descriptions, duplicates,
  generic execute and fetch-capable tools and unapproved servers, and drafts
  approved servers and permission rules.
- **`intake` skill** (analyst-invoked): imports the team's existing skills,
  runbooks, gotchas and case notes as untrusted data, runs safety checks,
  sorts items into generic, org, duplicate, conflict or rejected, cleans
  generic items and writes a merge report.
- **Private org overlay**: `docs/org-overlay.md` and an example overlay
  marketplace and plugin (`soc-triage-org`, skill `org-knowledge`) for org
  gotchas, known-benign patterns, runbooks and org context.
- **Other platforms and in-house MCP servers**:
  - platform roles (`triage/references/platform-roles.md`: `edr`, `siem`,
    `idp`, `sse`, `edge`, `cnapp`, `email`, `saas-audit`, `case`, `ti`,
    `vuln`, `asset`) with decisive questions per role;
  - the org-context "Approved MCP servers" table lists any platform with its
    role, origin (vendor or org-built), mode and skill; unlisted platforms
    count as not in use in pivots and sweeps;
  - core triage loads the org platform skill named in org-context, or the
    core method with the role questions; org skills never override the core
    rules, and conflicting text is reported;
  - org platform skills in the overlay (`docs/org-overlay.md`), a template
    (`docs/templates/platform-skill/`), and a worked example for an in-house
    asset inventory server in the example overlay;
  - vetting checks for other vendors' and organization-built MCP servers
    (`docs/mcp-tool-mapping.md`); `mcp-inventory` recognizes them and flags
    unlisted org-built servers and mode drift; new `entity.asset`
    capability;
  - threat model T16 and OWASP rows (ASI04, MCP04, MCP09, AST01).
- **Role-based correlation**: the pivot map, IoC sweep matrix and report,
  entity playbooks and attack-stage coverage are organized by role (EDR,
  IdP, SSE, edge, CNAPP, SIEM, SaaS audit, email), so any in-use platform with a role is pivoted and swept;
  roles with no platform are reported as not in use. Each vendor skill
  states its roles. New generic guidance for IdP, SIEM and email
  platforms in `methodology.md`, an email-message entity playbook and a
  phishing correlation recipe; the untrusted-data table covers identity,
  email and inventory sources.
- **Customizing guide** (`docs/customizing.md`): the three layers
  (upstream, team overlay, analyst laptop), where each kind of change goes,
  copy-by-hand steps for the overlay and platform skills, upgrade steps per
  layer, and a fork checklist.
- **Publishing and private mirrors**: issue templates that require
  synthetic data and route security reports to private reporting; release
  integrity in `SECURITY.md` (protected tags, commit SHA in release notes;
  signing planned); a maintainer
  repository-settings checklist in `CONTRIBUTING.md`; private-mirror steps in
  `docs/customizing.md` (mirror instead of fork, fetch-only upstream remote,
  tag sync checked against release notes, internal re-tagging); threat model T6 and T15 and
  OWASP LLM02, LLM03, AST02 and AST09 updated.
- **Organization deployment**: `docs/org-deployment.md` and
  `docs/examples/managed-settings.example.json` (pinned managed marketplace,
  allowlists, per-user identity, managed permission rules, audit, pilot).
- **Governance**: threat model, OWASP control matrix (LLM 2025, Agentic
  2026, MCP 2025, AST10), setup guide with least-privilege MCP credentials,
  MCP tool mapping, optional opt-in MCP audit hook outside the plugin.
- **CI**: skill linter (frontmatter, no `allowed-tools`, Markdown-only
  plugin, links, gotcha format, no org-scoped entries, hidden Unicode, IP,
  email and denylist leak scan with `--denylist`), markdownlint, gitleaks
  over full history, plugin validation; SHA-pinned actions; Dependabot.
  The linter checks every plugin in the marketplace (or `--plugin DIR`), and
  `--overlay` lints a private org overlay with the same safety checks,
  allowing `O-` gotchas and skipping the email and IP scan. The example
  overlay ships a CI workflow that runs it, and the public CI lints and
  validates the example overlay.
- **Evals**: 43 synthetic cases, including 13 adversarial ones (injection,
  fake approval, exclusion requests, URL lures, unbounded queries,
  duplicate and unapproved servers, fetch-capable tools, known-benign
  suppression, an org skill claiming pre-approval, an unlisted in-house
  server), and two platform cases routed by role (an IdP triage and an IoC
  sweep through an EDR and email platform with no skill). Optional
  `setup.org_skills` in the case format.

### Upgrade notes

- First release: nothing to migrate.
- If you tried earlier unreleased drafts: vendor skills moved from
  `soc-triage:<vendor>` to the optional plugin as
  `soc-triage-vendors:<vendor>`. Install it with
  `claude plugin install soc-triage-vendors@soc-triage-skills`, and update
  the Skill column in org-context and any permission rules or notes that name
  the old skills. The ticket template is now `templates/case-ticket.md`, and
  vendor MCP settings moved from `docs/setup.md` to `docs/vendors.md`.
- If you drafted an org-context from earlier unreleased versions: the
  "Approved MCP servers" table now has `Platform | Role | Tool name prefix |
  Delivered by | Origin | Mode | Skill` columns. Old four-column tables are
  still read, but roles and skills are then inferred, and platforms missing
  from the table count as not in use.
- Branch protection: while the project has one maintainer, changes are
  merged by pull request with passing CI; two approvals
  for `plugins/` apply once there are two or more maintainers (see
  `docs/threat-model.md`, residual risks). Review each release diff before
  pinning it.
- Commits and release tags are not signed in this release. Check that the
  tag's commit matches the SHA in the release notes (`docs/setup.md`).

[Unreleased]: https://github.com/virtueistheonlygood/soc-triage-skills/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/virtueistheonlygood/soc-triage-skills/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/virtueistheonlygood/soc-triage-skills/releases/tag/v0.1.0
