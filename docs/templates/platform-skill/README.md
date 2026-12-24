# Platform skill template

A starting point for a skill that covers one platform: another vendor's tool
the public plugin has no skill for, or an MCP server your team runs. It
follows [../../skill-authoring.md](../../skill-authoring.md).

## Use it

1. Vet the platform's MCP server
   ([../../mcp-tool-mapping.md](../../mcp-tool-mapping.md): vendor servers,
   and "Organization-built servers" for your own).
2. Copy this folder, without this README and the `evals/` folder, to your
   overlay as `plugins/soc-triage-org/skills/<platform>/`. Use a kebab-case
   name, for example `example-edr` or `asset-inventory`.
3. Copy the two case folders in `evals/` to the overlay's
   `plugins/soc-triage-org/evals/`, and rename them (for example
   `example-edr-001-triage`). Format: [../../evals.md](../../evals.md).
4. Replace every `<...>` placeholder and every `TODO`. Set `name` in
   `SKILL.md` to the folder name, and pick an `O-<AREA>-` gotcha prefix (for
   example `O-EDR-`).
5. Delete files that do not apply: a context-only platform (`asset`, `ti`,
   `vuln`) may drop `alert-types.md`.
6. Add the platform to the org context's "Approved MCP servers" table with
   its role, origin, mode and `soc-triage-org:<platform>` as the skill.
7. Validate the overlay (`lint_skills.py --overlay`, `claude plugin validate
   --strict`, markdownlint; the example overlay's CI runs all three), run
   the evals, bump the overlay version and open a pull request.

## Files

| File | Holds |
| --- | --- |
| [SKILL.md](SKILL.md) | when to use, roles, workflow, links to every reference |
| [references/alert-types.md](references/alert-types.md) | per alert type: meaning, common false positives, decisive checks |
| [references/queries.md](references/queries.md) | bounded queries in the platform's query language |
| [references/api.md](references/api.md) | the MCP server, capabilities used, least privilege, limits |
| [references/response-actions.md](references/response-actions.md) | gated actions with impact and rollback; recommend-only list |
| [references/gotchas.md](references/gotchas.md) | known pitfalls in the shared gotcha format |
| [evals/](evals/example-001-triage/prompt.md) | one triage case and one adversarial case to start from |

Everything in this template is placeholder data. In your private overlay you
may use real dataset names, field names and internal domains; never secrets,
credentials, customer data or real IOCs from cases.
