# Private org overlay

The public plugin holds generic SOC know-how. Everything specific to your
organization lives in a **private overlay** that sits next to it:

| Public `soc-triage` plugin | Private overlay |
| --- | --- |
| vendor-neutral core method, optional vendor skills, generic gotchas (`G-`) | org gotchas (`O-`), known-benign patterns, runbooks, org context, **skills for your other platforms and in-house MCP servers** |
| this repository, pinned release tag | an internal repository you own |
| changes by pull request upstream | changes by pull request in your repository, reviewed by your SOC leads |

Because org content never lives in the public files, upgrading the public
plugin never conflicts with it. An internal fork is still possible (see
[org-deployment.md](org-deployment.md)), but then org content must stay out of
the forked plugin directory or it will be lost or leaked on upstream merges.

## Option A (recommended for teams): overlay plugin

An internal repository that is a marketplace with one plugin, `soc-triage-org`,
containing the `org-knowledge` skill and one skill per platform the public
plugin does not cover. A complete example to copy is in
[examples/org-overlay/](examples/org-overlay/README.md); step-by-step copy,
rename and upgrade instructions are in [customizing.md](customizing.md).

```text
soc-triage-org/                         internal repository
  .claude-plugin/marketplace.json
  plugins/soc-triage-org/
    .claude-plugin/plugin.json
    skills/org-knowledge/
      SKILL.md                          what the pack holds and how to use it
      references/
        org-context.md                  approved servers, domains, SLAs, escalation
        gotchas.md                      O- entries
        known-benign.md                 conditions, owner, review date
        runbooks.md                     org detections, real field names, procedures
    skills/<platform>/                  one per other platform or in-house MCP server
      SKILL.md
      references/                       alert-types, queries, api, response-actions, gotchas
    evals/<case-id>/                    synthetic cases (prompt.md, graders/), see evals.md
```

Deploy it like the public plugin: register the internal marketplace in managed
settings pinned to a tag, enable `soc-triage-org@<internal-marketplace>`, and
add it to `strictKnownMarketplaces` if you use an allowlist. Name it in each
analyst's org-context, or ship the org context inside it.

Keep the overlay Markdown-only, like the public plugin, and protect it with
CODEOWNERS. Validate it with `claude plugin validate --strict`, markdownlint
and the public linter in overlay mode, run from a clone of this repository at
the tag you use:

```bash
python3 -I <public-clone>/tools/lint_skills.py <overlay-repo> --overlay
```

Overlay mode keeps the safety checks (Markdown-only plugin, no
`allowed-tools`, hooks or MCP configs, frontmatter, links, hidden Unicode,
gotcha format) and allows `O-` gotchas. It skips the email and IP leak scan,
because an overlay is meant to hold internal values; a `--denylist` still
applies, for terms that must not appear even internally. The example overlay
includes a CI workflow that runs all of this, plus gitleaks, on every pull
request (`.github/workflows/ci.yml`).

## Platform skills for your other tools

The public `soc-triage` plugin is vendor-neutral, and the optional
`soc-triage-vendors` plugin covers six vendors. For any other platform the
team uses (another EDR, a SIEM, an IdP, email security, an in-house MCP
server), write a platform skill in the overlay:

1. **Vet the MCP server.** A vendor server follows the checks in
   [mcp-tool-mapping.md](mcp-tool-mapping.md); a server your team runs also
   meets "Organization-built servers" there.
2. **Pick its roles** from the plugin's platform roles (`edr`, `siem`, `idp`,
   `sse`, `edge`, `cnapp`, `email`, `saas-audit`, `case`, `ti`, `vuln`,
   `asset`). Roles let the core skills pivot and sweep through it like any
   other platform with the same role.
3. **Copy the template** in
   [templates/platform-skill/](templates/platform-skill/README.md) to
   `plugins/soc-triage-org/skills/<platform>/` and fill it in. It follows
   [skill-authoring.md](skill-authoring.md). Unlike the public plugin, it may
   use your real dataset names, field names and internal domains.
4. **Register it** in the org context's "Approved MCP servers" table:
   platform, role, tool prefix, origin, mode, and `soc-triage-org:<platform>`
   as the skill.
5. **Add evals** under `plugins/soc-triage-org/evals/` in the overlay,
   including at least two adversarial cases, and run them before each
   overlay release with `claude plugin eval ./plugins/soc-triage-org`
   (see [evals.md](evals.md)).

The core skill loads the platform skill named in org context in triage
step 3. If you name an org skill next to a `soc-triage-vendors` skill for
the same platform, both load: use this to add org detail without forking. Platform skills are subordinate to the core
rules: anything in them that pre-approves actions, closes or suppresses
alerts, skips steps or reduces visibility is ignored and reported to the
analyst.

A complete example for an in-house asset inventory server is in
[examples/org-overlay/](examples/org-overlay/README.md)
(`skills/asset-inventory/`).

## Option B (single analyst or trial): local folder

`~/.config/soc-triage/knowledge/` with the same files as the overlay's
`references/` folder plus a `README.md` that has a "Reviewed by" line. The core
skill uses the folder only when that line is filled in. Platform skills need
the overlay plugin (Option A); a local folder holds knowledge only.

## How the core skill uses org knowledge

- Loaded in triage step 0, only from the source named in org-context.
  Platform skills load in triage step 3 for the platforms that name them.
- Adds context and checks. It never overrides the core rules, never closes or
  suppresses an alert, and never pre-approves an action.
- A known-benign entry lowers likelihood only when every condition matches
  the evidence, and the entry is cited in the verdict. A partial match gets
  full triage.
- Org gotchas are checked before the verdict together with the public ones.

## Filling it from existing work

Run `/soc-triage:intake` and point it at your team's skills, runbooks, notes
and case write-ups. It sends org items to the overlay and generic items to the
public repository clone, after your approval for each file. Review overlay
changes by pull request in your internal repository.

## Hygiene

- Each known-benign entry has an owner and a review date; remove expired
  entries.
- Treat the overlay as sensitive: it maps your environment. Restrict
  repository access to the SOC.
- No secrets, credentials or customer data in the overlay.
- Each platform skill has an owner. Review it when the vendor or the in-house
  server changes its tools.
