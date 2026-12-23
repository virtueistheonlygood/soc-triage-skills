# Working on this repository

This file guides Claude Code when maintaining the repository. It is not part
of the plugin and is not loaded by analysts who install it.

- Two plugins: `plugins/soc-triage/` (vendor-neutral core: no vendor names)
  and `plugins/soc-triage-vendors/` (optional vendor skills). Keep both
  Markdown only: no code, hooks, MCP servers or `allowed-tools`.
  `tools/lint_skills.py` enforces this.
- Follow `docs/skill-authoring.md` for every vendor skill.
- Use synthetic data only (example domains, documentation IP ranges, made-up
  IDs). Never add real organization data, even from the maintainer's own
  environment.
- When a control changes, update `docs/owasp-mapping.md` and
  `docs/threat-model.md` in the same change.
- Skill changes bump the plugin version and add a CHANGELOG entry.
- Before finishing a change, run `python3 -I tools/lint_skills.py` and
  `claude plugin validate .`.
- Write all documentation in English.
