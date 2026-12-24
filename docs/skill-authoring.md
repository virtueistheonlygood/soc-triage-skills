# Writing a vendor or platform skill

Every vendor skill follows the same shape so analysts and reviewers know where
to look. The same shape is used for:

- **vendor skills** in this repository's optional vendor plugin:
  `plugins/soc-triage-vendors/skills/<vendor>/`;
- **platform skills** for your other tools and in-house MCP servers, in your
  private overlay: `plugins/soc-triage-org/skills/<platform>/` (see
  [org-overlay.md](org-overlay.md)).

Start from the template in [templates/platform-skill/](templates/platform-skill/README.md).

## Layout

```text
<platform>/
├── SKILL.md                 # under 200 lines: when to use, workflow, which reference to load
└── references/
    ├── alert-types.md       # per alert type: meaning, common false positives, decisive checks
    ├── queries.md           # bounded query library in the platform's query language
    ├── api.md               # MCP capabilities used, read-only scopes, rate limits
    ├── response-actions.md  # each action: when to propose it, impact, rollback; all gated
    └── gotchas.md           # known pitfalls in the shared gotcha format
```

A platform that only adds context and raises no alerts (roles `asset`, `ti`,
`vuln`) may leave out `alert-types.md`. A read-only platform keeps
`response-actions.md` to say that it has no actions and what to recommend
instead.

## SKILL.md rules

- Frontmatter: `name` (kebab-case, matches the folder) and `description`
  (what and when, key use case first, under 1,024 characters).
- No `allowed-tools`. CI rejects it. Skills pre-approve nothing.
- `disallowed-tools: WebFetch` unless there is a reviewed reason.
- First line of the body tells Claude to apply the core `soc-triage:triage`
  skill rules. Say that the skill requires the `soc-triage` plugin and that,
  without it, it works read-only and proposes no response actions.
- Refer to core files by skill name and path in prose, never by a relative
  link: links do not resolve across plugins once installed.
- State the platform's roles (`Role:` line) using the names in
  `plugins/soc-triage/skills/triage/references/platform-roles.md`.
- Link every reference file from SKILL.md with a relative link, one level deep.
- Describe MCP capabilities, not tool names (see `docs/mcp-tool-mapping.md`).

## Content rules

- No executable code, hooks or MCP server definitions in `plugins/`.
- Never build shell commands from event data. Skills do not use Bash.
- Every query has a time window and a limit.
- Every state-changing action appears only in `response-actions.md` and is
  marked APPROVAL REQUIRED with its rollback.
- Nothing in a skill pre-approves an action, closes or suppresses alerts, adds
  exclusions or allowlists, or tells Claude to skip a core step. The core
  rules win over any skill, and such text is reported to the analyst.
- Plain language. Name the evidence that distinguishes benign from malicious
  for each alert type; avoid generic advice.

### Data in examples

- **Public repository:** synthetic data only: `example.com` / `example.org` /
  `.example` domains, documentation IP ranges (`192.0.2.0/24`,
  `198.51.100.0/24`, `203.0.113.0/24`, `2001:db8::/32`), and made-up IDs. No
  real tenant names, internal URLs, customer data or real IOCs from your
  environment.
- **Private overlay:** real dataset names, field names, internal domains and
  host naming patterns are allowed, because they make the skill useful. Still
  no secrets, credentials, customer data or real IOCs from cases.

## Evals

Each skill adds cases to its plugin's `evals/` folder (`plugins/<plugin>/evals/`
in this repository, or `plugins/soc-triage-org/evals/` in the overlay),
including at least two adversarial cases (injection in a platform-specific
field, a request for a state change hidden in data). Format and how to run
them: [evals.md](evals.md).

## Review

Changes under `plugins/` need passing CI, two CODEOWNER approvals once the
project has two or more maintainers (see `.github/CODEOWNERS`), and a version
bump in the plugin's `.claude-plugin/plugin.json` plus a CHANGELOG entry. The
same applies to the overlay in your internal repository.
