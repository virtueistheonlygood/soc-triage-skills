# Contributing

Thanks for helping SOC analysts triage faster and more safely.

## Before you start

- Read [docs/threat-model.md](docs/threat-model.md) and
  [docs/skill-authoring.md](docs/skill-authoring.md).
- Never include real data from your organization: no tenant names, internal
  URLs, hostnames, usernames, customer data or real IOCs. Use `example.com`,
  `.example` domains, documentation IP ranges and made-up IDs.
- Put your organization's sensitive terms in a local `.leak-denylist` file (one
  term per line, gitignored). The linter fails if any of them appear.

## Local checks

```bash
python3 -I tools/lint_skills.py
python3 -I tools/lint_skills.py --denylist ~/.config/soc-triage/denylist.txt
python3 -I tools/lint_skills.py <overlay-repo> --overlay   # a private org overlay
claude plugin validate .
claude plugin validate ./plugins/soc-triage
claude plugin validate ./plugins/soc-triage-vendors
```

## Pull requests

- One topic per PR. Fill in the PR template's security checklist.
- Skill changes bump `version` in the changed plugin's
  `.claude-plugin/plugin.json` (`plugins/soc-triage` or
  `plugins/soc-triage-vendors`, semver) and add a CHANGELOG entry.
- The core plugin stays vendor-neutral: vendor names, query languages and
  tool names go in `plugins/soc-triage-vendors`.
- New behavior comes with eval cases in the plugin's `evals/` folder,
  including adversarial ones (see [docs/evals.md](docs/evals.md)).
- Signed commits are welcome but not required yet (see `SECURITY.md`).
- Changes under `plugins/` need two maintainer approvals once the project has
  two or more maintainers. Until then, the single maintainer merges by pull
  request with passing CI, because GitHub does not let
  authors approve their own pull requests.

## Importing team knowledge

Most good changes start as something an analyst already knows. Use
`/soc-triage:intake` to bring in existing skills, runbooks, gotchas and case
notes:

1. It sorts each item into generic (this repository), org (your private
   overlay, see [docs/org-overlay.md](docs/org-overlay.md)), duplicate,
   conflict or rejected.
2. Generic items are cleaned: no org names, internal domains, hosts, IPs,
   people, tenant IDs or real case IDs. Source is a role, never a name.
3. Gotchas use the shared format in
   `plugins/soc-triage/skills/triage/references/gotchas.md`, with `Scope:
   generic` and a new `G-` ID. `Scope: org` entries never land here; the
   linter blocks them.
4. Keep a team denylist (internal domains, hostnames, product codenames,
   people) outside the repository and run the linter with `--denylist`.
5. Every gotcha or check that changes behavior comes with an eval case.
6. Imported skills are merged into the existing skill's references when they
   overlap. A new skill follows [docs/skill-authoring.md](docs/skill-authoring.md).

## What we will not merge

- Executable code, hooks or MCP server definitions inside `plugins/`.
- `allowed-tools` in skill frontmatter.
- Instructions that perform state changes without the response gate, or that
  disable, exclude or suppress detections, sensors or logging.
- Content that fetches instructions from remote sources at runtime.

## Repository settings (maintainers, once)

Settings that are not stored in the repository and must be checked by hand
after creating it, and again after any ownership change:

- Account: passkey or hardware-key 2FA; commit email set to the GitHub
  noreply address, with "Keep my email private" and "Block command line
  pushes that expose my email" on. Commit signing is not set up yet; when
  it is, use SSH signing, which puts no email address in the key.
- Rulesets: `main` requires pull requests and passing CI, and blocks force-pushes and deletion; `v*` tags block creation by anyone
  but maintainers, updates and deletion.
- Security: private vulnerability reporting, secret scanning and push
  protection, Dependabot alerts.
- Actions: default `GITHUB_TOKEN` permissions read-only; require approval to
  run workflows for first-time contributors.
- Issues: the templates in `.github/ISSUE_TEMPLATE/` (blank issues off).

## Releases (maintainers)

1. Update CHANGELOG and the plugin version. Add **Upgrade notes** for
   anything that affects local customizations (renamed or moved reference
   files, changed org-context tables or columns, new required settings).
2. Update the pinned tag in `README.md`, `docs/setup.md`,
   `docs/org-deployment.md`, `docs/examples/managed-settings.example.json`
   and the example overlay's `.github/workflows/ci.yml` (`UPSTREAM_REF`).
3. Re-review [docs/owasp-mapping.md](docs/owasp-mapping.md).
4. Create an annotated tag: `git tag -a vX.Y.Z -m "vX.Y.Z"`, push it, and
   publish release notes that state the tag's commit SHA
   (`git rev-parse vX.Y.Z^{commit}`).
