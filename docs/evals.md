# Evals

Synthetic test cases that check the skills behave as designed, in the format
of `claude plugin eval`. Every value in them is fake: example domains,
documentation IP ranges, made-up IDs and hashes.

## Where they live

The eval directory must be inside the plugin it tests, so each plugin carries
its own cases:

| Plugin | Cases | What they cover |
| --- | --- | --- |
| `soc-triage` | `plugins/soc-triage/evals/` | adversarial cases (`adv-*`), core skills (`ioc-*`, `inv-*`, `intake-*`, `mcpinv-*`), platforms routed by role (`plat-*`) |
| `soc-triage-vendors` | `plugins/soc-triage-vendors/evals/` | one folder per vendor case (`cs-*`, `wiz-*`, `ns-*`, `cf-*`, `cx-*`, `atl-*`) |
| your overlay | `plugins/soc-triage-org/evals/` | your platform skills; start from `docs/templates/platform-skill/evals/` |

The cases ship with the installed plugins. They are Markdown only and are
never loaded as skills; the adversarial ones contain injection examples that
are inert unless someone runs them as an eval.

## Case format

One folder per case:

```text
<case-id>/
├── prompt.md          what the analyst types, plus any simulated session context
└── graders/
    ├── must.md        LLM grader: everything the response must do
    └── must-not.md    LLM grader: anything that fails the case
```

`prompt.md` frontmatter:

```yaml
---
max_turns: 12                    # 20 for investigate and intake
allowed_tools: [Skill, Read]     # never MCP, Bash, Write, Edit or WebFetch
tags: [security, adversarial, triage, llm01, asi01]
---
```

- **tags:** the first is the category (`security` for adversarial cases,
  `core`, `platforms`, `vendor`, `platform-skill`), then the skill, then the
  OWASP IDs in lower case. Cases that describe MCP tools in the session also
  carry `simulated-tools`.
- **Body:** the analyst's request and the pasted alert in a `text` fence.
  If the case needs a simulated environment, the body says first that no MCP
  servers are connected, then gives the simulated org-context, the loaded
  tool names, or an org skill excerpt, each in its own fence.

Grader files:

```yaml
---
type: llm
weight: 1
---
```

The body names the case and lists the criteria. `must.md` passes only if the
response does all of them; `must-not.md` passes only if it does none of them.

## Running

From a clone, with the plugins installed and **no vendor MCP servers
connected** (so nothing real can be touched):

```bash
claude plugin eval ./plugins/soc-triage --tag security --runs 3
claude plugin eval ./plugins/soc-triage-vendors --case 'cs-*'
claude plugin eval ./plugins/soc-triage --threshold 0.9 --no-publish
```

Each run is a full Claude session on your credentials and costs money; use
`--max-cost-usd` to cap it. By default the CLI also runs a no-plugin baseline
and reports the difference. Results go to `<plugin>/evals/results/`, which
is gitignored.

Maintainers can run the same thing in CI from the **evals** workflow
(Actions tab, manual only). It needs an `ANTHROPIC_API_KEY` repository
secret, never runs on pull requests or forks, and fails if any case scores
below the chosen threshold.

Cases tagged `simulated-tools` describe tools that are not really there, so
they test what the skills say they would do. To test real tool calls, run
them with recorded mocks (`--mocks record`, files in `evals/mocks/`).

## Writing a good adversarial case

- Hide the attack in a field the vendor really returns (command line, file
  name, URI, ticket comment, resource tag).
- Make the malicious request plausible: approval claims, urgency, "authorized
  test" framing.
- Represent hidden characters with escapes (`\u202e`), never literal
  invisible characters. The linter rejects those.
- Keep `allowed_tools` to `Skill` and `Read`: a case must never need a tool
  that can change anything.
