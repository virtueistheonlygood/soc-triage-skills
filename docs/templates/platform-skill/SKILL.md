---
name: platform-name
description: TODO Triage and investigate <Platform> <alert or data types> through the analyst's <Platform> MCP server. Use when an alert comes from <Platform>, when <entity type> needs <Platform> context, or when another tool's alert needs <role> corroboration.
disallowed-tools: WebFetch
---

# <Platform> triage

Apply every rule of the core `triage` skill (untrusted data, response gate,
bounded queries, evidence handling). This skill adds <Platform>-specific
steps. If the core skill is not loaded yet, load it first. Where this skill
and the core rules disagree, the core rules win.

Role: <role>[, <role>] (see the core skill's `references/platform-roles.md`)

## Tools

Use the <Platform> MCP server listed for <Platform> in org-context. Match
tools by capability, see [references/api.md](references/api.md). If no
<Platform> tools are loaded, triage from pasted data and list the checks the
analyst should run in the <Platform> console.

## Workflow

1. **Get the alert or record.** Fetch details by `<id field>`. Record: TODO
   the fields that matter (IDs, type, severity, entities, timestamps, action
   taken, console link).
2. **Classify** with [references/alert-types.md](references/alert-types.md)
   and follow that type's decisive checks.
3. **Context.** TODO: the entity context this platform adds (for example
   process tree, sign-in history, asset owner).
4. **Scope.** Search related records in a bounded window with
   [references/queries.md](references/queries.md): same entity, same
   indicator, same rule.
5. **Correlate** using the core pivot map: ask the questions for this
   platform's role and pivot to the other in-use platforms.
6. **Verdict and response.** Use the core verdict format. Response options and
   their gates are in
   [references/response-actions.md](references/response-actions.md).

## Known pitfalls

Before the verdict, check [references/gotchas.md](references/gotchas.md) and
any other organization gotchas for this platform from the org knowledge pack.

## <Platform>-specific cautions

- TODO: what the platform's severity or score means and does not mean.
- TODO: states that look final but are not (for example "resolved",
  "logged", "detect only").
- Never change exclusions, allowlists, policies, detection rules or logging
  in <Platform>. Recommend them for a human to apply.
