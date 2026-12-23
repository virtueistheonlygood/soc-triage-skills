# IoC sweep report

```markdown
## IoC sweep: <source of the IoCs, e.g. report name, alert ID, email>

**Window:** <start> to <end> UTC  **Tools checked:** <list>  **Not available:** <list>

### Summary
<2-3 sentences: how many IoCs, how many seen, the most important finding>

### Dispositions
| IoC (defanged) | Type | Fidelity | TI context | Sightings | Disposition | Confidence |
| --- | --- | --- | --- | --- | --- | --- |

### Sighting matrix
One column per in-use platform, labeled with its role. Roles not in use: <list>
| IoC | <Platform> (edr) | <Platform> (sse) | <Platform> (edge) | <Platform> (idp) | <Platform> (siem) |
| --- | --- | --- | --- | --- | --- |
| <ioc> | 3 hosts, allowed, first 2026-.. | not seen | blocked x12 | 1 sign-in | 2 log hits |

### Affected entities
| Entity | Type | IoCs | First / last seen | Blocked or allowed | Next step |
| --- | --- | --- | --- | --- | --- |

### Set aside
| Value | Reason |
| --- | --- |

### Suspected prompt-injection or deception in the source
<quoted, defanged, or "none observed">

### Recommended actions
- Investigate: <entities> (hand to soc-triage:investigate)
- Block (action cards): <card IDs>
- Tuning or detection ideas for humans: <list>

### Queries run
| Tool | Query | Window | Results |
| --- | --- | --- | --- |
```
