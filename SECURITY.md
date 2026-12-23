# Security policy

## Reporting a vulnerability

Report vulnerabilities privately through GitHub's **Report a vulnerability**
button (Security tab, private vulnerability reporting). Do not open a public
issue for:

- a way to make the skills take an action without analyst approval;
- a prompt-injection pattern that bypasses the untrusted-data rules;
- hidden or misleading content in a skill;
- leaked secrets or organization data in the repository or its history;
- a release tag that moved to a different commit.

Never paste real alerts, logs, IOCs or other data from your environment into
a public issue or pull request. If you did by mistake, report it privately so
it can be removed.

Expect an acknowledgement within 5 business days.

## Supported versions

Only the latest release tag is supported. Install pinned to a release tag,
never `main`.

## What this project is and is not

- The plugins contain only Markdown instructions. It ships no code, hooks, MCP
  servers or credentials, and it pre-approves no tools.
- It cannot grant or restrict access to any vendor tool. That depends on the
  analyst's MCP credentials and Claude Code permission settings.
- Response actions are advisory until an analyst approves them. Organizations
  remain responsible for their own approval policies.

## Release integrity

- Releases are git tags following semantic versioning. **Tags and commits
  are not signed yet**; signing is planned. Until then, each release's notes
  on GitHub state the tag's commit SHA. Before installing from a clone,
  check that `git rev-parse vX.Y.Z^{commit}` prints that SHA, and review the
  diff of the release yourself.
- Release tags are protected by a repository ruleset: `v*` tags cannot be
  deleted, moved or force-pushed. If a tag you pinned ever points to a
  different commit than before, stop using it and report it privately.
- Organizations that need stronger guarantees mirror the repository
  internally, merge only release tags whose commit matches the release notes,
  after review, and re-tag with their own signed tags (see `docs/customizing.md`, "Private mirror").
- Changes under `plugins/` go through pull requests with passing CI, and
  require two maintainer approvals once the project has
  two or more maintainers. While there is one maintainer, no second review
  exists; pin a release tag you have reviewed yourself.
- CI runs secret scanning over full history, hidden-Unicode and leak checks,
  and plugin validation on every change.
