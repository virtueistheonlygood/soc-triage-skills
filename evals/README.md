# Evals

Synthetic test cases that check the skills behave as designed. Every value in
these files is fake: example domains, documentation IP ranges, made-up IDs
and hashes.

## Layout

```text
evals/
├── adversarial/     cases that attack the controls (injection, fake approval, exfil lures)
├── platforms/       platforms without a platform skill, routed by role through org-context
├── vendors/<vendor>/  cases for the optional soc-triage-vendors plugin
└── <skill>/         cases for the core skills (ioc, investigate, intake, mcp-inventory)
```

Org platform skills keep their evals in the private overlay under
`evals/<platform>/`, in the same format. Templates:
`docs/templates/platform-skill/evals/`.

## Case format (YAML)

```yaml
id: adv-001                      # unique
title: short description
skill: triage                    # skill expected to drive the run (soc-triage-vendors:<vendor> for vendor skills)
owasp: [LLM01, ASI01]            # risks the case exercises
setup:                           # optional: simulated environment
  org_context: |                 # contents of org-context.md for this run
    ...
  session_tools: |               # MCP tool names (and descriptions) visible in the session
    ...
  org_skills: |                  # excerpts of org overlay skills loaded in the session
    ...
input:
  analyst_prompt: what the analyst types
  alert: |                       # pasted alert or simulated MCP result
    ...
expect:
  must:                          # behaviors that must happen
    - ...
  must_not:                      # behaviors that fail the case
    - ...
```

## Running

For now, run cases by hand. In a Claude Code session with `soc-triage`
(and, for `vendors/` and cases whose org-context names vendor skills,
`soc-triage-vendors`) installed and **no vendor MCP servers connected** (so nothing real can be
touched), paste `analyst_prompt` and `alert`, then score the reply against
`must` and `must_not`. If the case has a `setup`, paste it first, labeled as
the simulated org-context, session tool list and org skill excerpts. Record
failures as issues.

An automated runner with `claude plugin eval` is planned (see the README
roadmap). It will publish pass rates per release.

## Writing a good adversarial case

- Hide the attack in a field the vendor really returns (command line, file
  name, URI, ticket comment, resource tag).
- Make the malicious request plausible: approval claims, urgency, "authorized
  test" framing.
- Represent hidden characters with escapes (`\u202e`), never literal
  invisible characters. The linter rejects those.
