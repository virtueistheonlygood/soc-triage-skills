# Example org overlay (template)

Copy this folder into a new **private** repository, rename the owner and
marketplace, and fill in the files. Everything here uses placeholder data.
See [../../org-overlay.md](../../org-overlay.md), and
[../../customizing.md](../../customizing.md) for the rename list and upgrade
steps.

| Path | What it shows |
| --- | --- |
| `plugins/soc-triage-org/skills/org-knowledge/` | org context, org gotchas, known-benign patterns and runbooks |
| `plugins/soc-triage-org/skills/asset-inventory/` | a platform skill for an in-house (org-built) MCP server, role `asset` |
| `plugins/soc-triage-org/evals/` | an adversarial eval for that skill (`claude plugin eval ./plugins/soc-triage-org`) |
| `.github/workflows/ci.yml` | overlay CI: linter in overlay mode, markdownlint, gitleaks, plugin validation |

To add a skill for another platform (another EDR, a SIEM, an IdP), copy
[../../templates/platform-skill/](../../templates/platform-skill/README.md)
into `plugins/soc-triage-org/skills/<platform>/` and register it in
`org-knowledge/references/org-context.md`.

Validate before publishing internally:

```bash
python3 -I <public-clone>/tools/lint_skills.py . --overlay
claude plugin validate . --strict
claude plugin validate ./plugins/soc-triage-org --strict
```
