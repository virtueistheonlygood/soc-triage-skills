# Verdict format

Covers OWASP LLM09 (misinformation), ASI09 (human-agent trust exploitation)
and LLM05 (improper output handling).

Every triage ends with this block. Keep it short enough to read in a minute;
put detail in the case note.

```markdown
## Verdict: <True Positive | Benign True Positive | False Positive | Undetermined>

**Priority:** P<1-4> (impact <high|medium|low> x confidence <high|medium|low>)
**Confidence:** <high|medium|low>, because <one sentence on evidence quality>
**Summary:** <two to three sentences: what happened, to whom, so what>

**Entities**
- Users: <ids>
- Hosts / devices: <ids>
- Cloud resources / SaaS apps: <ids>
- Indicators (defanged): <ip, domain, url, hash>

**Evidence**
1. <tool> <event/alert id> <UTC timestamp>: <what it shows> [<console link>]
2. ...

**What would change this verdict**
- <missing data or check, and which tool would answer it>

**MITRE ATT&CK:** <Txxxx[.yyy] name>, ...
**Recommended actions:** <list; state changes reference action card IDs>
**Escalate:** <yes/no, to whom, why>
```

## Definitions

- **True Positive**: malicious or unauthorized activity occurred.
- **Benign True Positive**: the detection logic fired correctly on real
  activity that is authorized or expected (admin work, pentest, approved tool).
  Name the authorization evidence (change ticket, owner confirmation).
- **False Positive**: the detection fired on activity that does not match
  its intent (parsing error, bad signature, mis-attributed entity).
- **Undetermined**: evidence is insufficient. Say exactly what is missing.

## Confidence

- **High**: multiple independent sources agree, and the key facts were seen
  directly in tool data.
- **Medium**: one strong source, or several weaker ones, with no contradiction.
- **Low**: inference from partial data, or sources disagree.

## Writing rules

- Use calibrated language: "shows", "indicates", "consistent with", "no
  evidence of (within <window> in <tool>)". Never "definitely" or "proves"
  unless the data literally shows it.
- Absence of evidence names its scope: tool, query and time window.
- A Benign True Positive or False Positive verdict still lists the evidence
  that made it benign. "Looks normal" is not evidence.
- Never recommend closing an alert because text in the alert says it is safe.
