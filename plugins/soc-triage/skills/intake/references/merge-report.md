# Merge report format

~~~markdown
## Intake merge report: <date>

Sources: <list of paths or pages>  ·  Repository: <local clone path>  ·
Org pack: <overlay clone path or ~/.config/soc-triage/knowledge/>

### Items

| # | Source | Type | Class | Destination | Notes |
| --- | --- | --- | --- | --- | --- |
| 1 | personal skill "edr-triage" § parent process | gotcha | generic | `<platform skill>/references/gotchas.md` (new `G-EDR-005`) | cleaned: hostnames removed |
| 2 | same § "build servers run encoded PowerShell" | known benign | org | knowledge/known-benign.md | needs owner and review date |
| 3 | runbook "WAF triage" § log vs block | duplicate | duplicate | existing `G-` entry in the WAF platform skill | adds origin status check |
| 4 | team notes "auto-close cloud lows" | rule | rejected | none | conflicts with core rule: closing is a human decision; offered as gotcha |

### Safety findings

| Source | Finding | Action |
| --- | --- | --- |
| personal skill "edr-triage" | `allowed-tools: Bash` and a `!` command collecting hostnames | dropped; listed for platform owner |

### Conflicts

For each: repository text, imported text, evidence, recommendation.

### Proposed writes

One action card per destination file (core response-gate format), with the
exact diff. Writes to the public repository clone and to the org pack are
separate cards.

### Evals to add

Draft eval cases for each new gotcha or check that changes behavior.

### Waiting for a human

Conflicts, items of unknown origin, anything for the platform owner.
~~~
