# Customizing for your team

How to adapt the plugin to your organization so that upgrading the public
plugin never overwrites or conflicts with your changes. Everything here is
done by copying and editing files; no scripts are needed.

## Three layers

| Layer | Where it lives | Who changes it | Holds |
| --- | --- | --- | --- |
| Upstream plugins `soc-triage` and optional `soc-triage-vendors` | this repository, installed at a pinned tag | upstream maintainers, by pull request | vendor-neutral core method; skills for six vendors; generic gotchas (`G-`) |
| Team overlay `soc-triage-org` | a private repository your team owns | your SOC leads, by pull request | org context, org gotchas (`O-`), known-benign patterns, runbooks, platform skills for your other tools and in-house MCP servers |
| Analyst laptop | `~/.config/soc-triage/` | each analyst | personal or trial copies of org context, the MCP inventory, a local knowledge folder |

The rule that keeps upgrades safe: **never edit the installed upstream
files.** Add your changes in the overlay or on the laptop, where an upgrade
of the upstream plugin cannot reach them.

## Where does this change go?

| You want to... | Put it in | Notes |
| --- | --- | --- |
| list your platforms and the MCP servers you configured for them, roles, SLAs, crown jewels, escalation, ticket project | org context: overlay `org-knowledge/references/org-context.md`, or `~/.config/soc-triage/org-context.md` | the overlay copy is the team's source; the laptop copy is for a single analyst or a trial |
| record a pitfall specific to your environment | overlay `org-knowledge/references/gotchas.md` (`O-` entry) | |
| record expected activity (scanners, admin jobs, test tenants) | overlay `org-knowledge/references/known-benign.md` | every entry has conditions, an owner and a review date |
| document an org detection, dataset or procedure | overlay `org-knowledge/references/runbooks.md` | real field names are fine here |
| cover another vendor's tool or an in-house MCP server | overlay platform skill `skills/<platform>/` | [org-overlay.md](org-overlay.md), "Platform skills for your other tools" |
| add org detail to a vendor covered by `soc-triage-vendors` (your datasets, your host groups) | overlay platform skill named in org context next to the vendor skill | both skills load: the vendor one and yours |
| try knowledge on your own laptop first | `~/.config/soc-triage/knowledge/` | used only when its `README.md` "Reviewed by" line is filled in |
| fix a generic mistake or add a generic gotcha | a pull request to this repository | see [CONTRIBUTING.md](../CONTRIBUTING.md); `/soc-triage:intake` sorts generic from org items |
| change the core rules or a vendor skill for your team only | do not: ask upstream, or add guidance in the overlay | overlay text that weakens the core rules is ignored and reported |
| run the plugin from your own repository | an internal fork, as a last resort | see [Forking](#forking-last-resort) |

## Start your overlay

Copy the example by hand into a new **private** repository. The `/.` at
the end of the source path also copies its hidden files (`.claude-plugin/`,
`.github/`, `.markdownlint-cli2.yaml`).

```bash
git clone https://github.com/virtueistheonlygood/soc-triage-skills.git
mkdir soc-triage-org
cp -R soc-triage-skills/docs/examples/org-overlay/. soc-triage-org/
cd soc-triage-org && git init
```

Then rename and fill in:

1. `.claude-plugin/marketplace.json`: set `owner.name` and
   `metadata.description` to your team. Keep the marketplace name
   `soc-triage-org` unless you already use that name.
2. `plugins/soc-triage-org/.claude-plugin/plugin.json`: set `author`, reset
   `version` to `0.1.0`, and set `description` and `license`.
3. `org-knowledge/references/org-context.md`: replace every example row with
   your platforms. Remove rows for tools you do not use; a platform not listed
   counts as "not in use".
4. `org-knowledge/references/gotchas.md`, `known-benign.md`, `runbooks.md`:
   delete the example entries and add yours.
5. `skills/asset-inventory/` and `evals/asset-001-notes-injection/`: these describe a
   fictional server. Delete them, or keep them only as a pattern until you
   have written your first platform skill. Delete its row in org context too.
6. `README.md`: rewrite it for your team.
7. `.github/workflows/ci.yml`: set `UPSTREAM_REPO` (this repository, or
   your fork or mirror) and `UPSTREAM_REF` to the tag you pin in managed
   settings. Keep the two in step when you upgrade.
8. Add a `.github/CODEOWNERS` for your SOC leads, and protect the main
   branch: pull requests, passing checks (the overlay CI), signed commits.

If you rename the plugin, the Skill column in org context uses the new name
(`<your-plugin>:<platform>`). The core skill finds the overlay through org
context, not by a fixed name.

The upstream `.gitignore` ignores files named `org-context.md`, so that an
analyst's copy is never committed upstream. Do not copy that rule into the
overlay: the overlay is where the team's org context is meant to live.

## Add a platform skill

Copy the template, then follow the five steps in
[org-overlay.md](org-overlay.md#platform-skills-for-your-other-tools):

```bash
cp -R soc-triage-skills/docs/templates/platform-skill \
  soc-triage-org/plugins/soc-triage-org/skills/<platform>
mkdir -p soc-triage-org/plugins/soc-triage-org/evals
mv soc-triage-org/plugins/soc-triage-org/skills/<platform>/evals/* \
  soc-triage-org/plugins/soc-triage-org/evals/
rmdir soc-triage-org/plugins/soc-triage-org/skills/<platform>/evals
rm soc-triage-org/plugins/soc-triage-org/skills/<platform>/README.md
```

Rename list for a new platform skill:

- `SKILL.md`: `name` (the folder name, kebab-case), `description`, the
  `Role:` line, and every `<...>` and `TODO`.
- `references/gotchas.md`: the `O-PLATFORM-` prefix becomes your area, for
  example `O-EDR-`.
- `references/api.md`: the real tool name prefix and the capabilities you
  use, with read-only mode stated.
- The eval case folders: their names and the case ID in each grader.

## Deploy the overlay

Register the overlay marketplace next to the public one in managed settings,
pinned to a tag of your own, and enable it. The public plugin's entry is in
[org-deployment.md](org-deployment.md); the overlay entry looks like this:

```json
{
  "extraKnownMarketplaces": {
    "soc-triage-org": {
      "source": { "source": "github", "repo": "<your-org>/soc-triage-org", "ref": "v0.1.0" },
      "autoUpdate": false
    }
  },
  "enabledPlugins": {
    "soc-triage-org@soc-triage-org": true
  }
}
```

A single analyst can instead run `claude plugin marketplace add` with the
overlay's repository or local path and install `soc-triage-org@soc-triage-org`.

## Upgrading

Each layer upgrades on its own schedule.

### Upstream plugin

1. Read the CHANGELOG entry for the new tag, especially **Upgrade notes**.
   They list changes to the org-context table, roles and file formats.
2. Review the diff between your pinned tag and the new one.
3. Change the pinned tag (managed settings `ref`, or re-add the marketplace
   with `#vX.Y.Z`), and `UPSTREAM_REF` in the overlay CI, so the overlay is
   linted by the same release's rules.
4. Apply the upgrade notes to your overlay and laptop files: new org-context
   columns, renamed roles, new gotcha fields.
5. Re-run `/soc-triage:mcp-inventory` on a pilot laptop and compare it with
   your org context.
6. Run the upstream security evals (`claude plugin eval
   soc-triage@soc-triage-skills --tag security`) and your overlay evals on the pilot
   before rolling out.

### Team overlay

1. Change files by pull request; CODEOWNERS review by SOC leads.
2. Validate: the overlay CI runs `lint_skills.py --overlay`, markdownlint,
   gitleaks and `claude plugin validate --strict`. Locally:
   `python3 -I <public-clone>/tools/lint_skills.py . --overlay`.
3. Run the evals of every platform skill you changed.
4. Bump the overlay version, tag it, and change the overlay `ref` in managed
   settings.

### Analyst laptop

- Replace the laptop `org-context.md` when the team publishes a new one.
- Re-run `/soc-triage:mcp-inventory` after any MCP server change, and fill in
  its "Reviewed by" line again.
- Move knowledge that proved useful from `~/.config/soc-triage/knowledge/`
  into the overlay by pull request, then remove it locally.

## Forking (last resort)

Fork only if you must review every upstream change before analysts get it,
or must sync the plugin through claude.ai organization settings (which needs
a private or internal repository). Even then, keep org content in the
overlay, not in the fork.

Checklist for an internal fork:

- Owner: replace `virtueistheonlygood/soc-triage-skills` with your
  `<owner>/<repo>` in `README.md`, `docs/setup.md`, `docs/org-deployment.md`,
  `docs/examples/managed-settings.example.json`,
  `.github/ISSUE_TEMPLATE/config.yml` and the example overlay's
  `.github/workflows/ci.yml`.
- Marketplace name: keep `soc-triage-skills` and the plugin names
  `soc-triage` and `soc-triage-vendors`, so skill names (`soc-triage:triage`)
  and permission rules stay the same. If you rename either, update managed settings, allowlist entries
  and every org context that names a skill.
- `.github/CODEOWNERS`: your maintainers.
- CI: keep the workflow, and review its pinned `claude-code` version and
  action SHAs when you merge upstream.
- Branch protection: pull requests, passing checks, signed commits.
- Local changes go in **new files** where possible, not edits to upstream
  files, so upstream merges stay clean. Record every edit to an upstream file
  in your fork's CHANGELOG.
- Merge upstream release tags, not `main`, and read each release's upgrade
  notes.

## Private mirror

How to keep a private copy of this public repository in your organization
without leaking internal work back to it.

### Create it

GitHub forks of a public repository are always public, so do not use
"Fork". Mirror it into a new, empty **private** repository instead (or use
GitHub's importer):

```bash
git clone --bare https://github.com/virtueistheonlygood/soc-triage-skills.git
cd soc-triage-skills.git
git push --mirror https://github.com/<your-org>/soc-triage-skills.git
cd .. && rm -r soc-triage-skills.git
```

Give it **private** visibility with access for the SOC team only. Avoid
"internal" visibility: it opens the repository to every member of the
enterprise, and write access to skills is write access to the instructions
analysts' agents follow.

### Never push to upstream from the mirror

In every working clone of the mirror, make the public repository fetch-only:

```bash
git remote add upstream https://github.com/virtueistheonlygood/soc-triage-skills.git
git remote set-url --push upstream DISABLE
```

A mistaken `git push upstream` then fails instead of publishing internal
commits. To contribute a generic fix upstream, use a **separate, clean clone
of the public repository**, never a branch of the mirror: clean the change
(no org names, hosts, IPs, people or tenants), run
`python3 -I tools/lint_skills.py --denylist <team denylist>`, and have a
second person read it before opening the pull request.

### Sync a release

1. `git fetch upstream --tags`.
2. Check the tag: `git rev-parse vX.Y.Z^{commit}` must print the commit
   SHA stated in the upstream release notes (upstream tags are not signed
   yet; see `SECURITY.md`). Stop if it differs, or if the tag points to a
   different commit than when you last saw it.
3. Review the diff from your current base, especially `plugins/`, and read
   the CHANGELOG upgrade notes.
4. Merge the tag into a branch, open a pull request, and let CI and your
   CODEOWNERS review it.
5. After merging, create your own signed tag (for example
   `vX.Y.Z-yourorg.1`) and point managed settings at it.

### Keep it separate from org data

The mirror holds the public plugins only. Org gotchas, known-benign
entries, runbooks, org context and platform skills go in the overlay
repository, which only the SOC can read.

### CI in a private organization

The workflow downloads gitleaks from GitHub releases and
`@anthropic-ai/claude-code` from npm, both pinned. On self-hosted runners or
GitHub Enterprise Server, allow those downloads or mirror them internally,
and keep the pins. Private repositories use Actions minutes.

### License

The repository is Apache-2.0. Keep `LICENSE`, and mark files you modify.

## Never

- Edit files of the installed plugin in place (`~/.claude/plugins/...`): the
  next install or upgrade replaces them.
- Put org data in the public plugin or in a pull request upstream.
- Put secrets, credentials, customer data or real IOCs from cases in any
  layer.
- Write overlay text that pre-approves actions, closes or suppresses alerts,
  skips steps or reduces visibility. The core skill ignores it and reports it.
