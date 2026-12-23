# Investigation report

```markdown
# Investigation: <case-id> - <short title>

**Question:** <one sentence>
**Window:** <start> to <end> UTC  **Status:** <ongoing | contained | closed>
**Analyst:** <name>  **Prepared:** <UTC timestamp>

## Bottom line
<3-5 sentences: what happened, scope, whether it is ongoing, what decision is needed>

## Verdict
<core verdict block: verdict, priority, confidence, MITRE>

## Scope
| Entity | Type | Role in incident | Evidence | Status |
| --- | --- | --- | --- | --- |
| <id> | user/host/ip/resource | compromised / targeted / used for C2 / not affected | <event IDs> | contained? |

Entities beyond the pivot limit (listed, not investigated): <list>

## Timeline (UTC)
| Time | Tool | Entity | Activity | Blocked/allowed | Event ID |
| --- | --- | --- | --- | --- | --- |

## Hypotheses
| Hypothesis | Supporting evidence | Contradicting evidence | Status |
| --- | --- | --- | --- |

## Attack stage coverage
| Stage | Result | Evidence or gap |
| --- | --- | --- |

## Indicators (defanged)
| IoC | Type | Fidelity | Seen on | Disposition |
| --- | --- | --- | --- | --- |

## Actions
| Card ID | Action | Target | Status | Result |
| --- | --- | --- | --- | --- |

## Gaps and open questions
- <missing tools, retention limits, unanswered questions, owners>

## Recommendations
- Containment and eradication still pending: <list>
- Detection and tuning ideas (for humans): <list>
- Lessons learned candidates: <list>

## Suspected prompt-injection or deception artifacts
<quoted, defanged, or "none observed">

## Queries run
| Tool | Query | Window | Results |
| --- | --- | --- | --- |
```
