# Case ticket draft

Draft only, for the team's case system (the platform with role `case` in
org-context). Creating, editing, commenting on or transitioning a ticket is a
state change: propose it as an action card and wait for approval. Use the
project key and issue type from org-context.

**Summary:** [P<n>] <verdict> - <short description> - <primary entity>

**Description:**

```text
Source alert: <tool> <alert id> (<rule>)
Detected (UTC): <first seen> - <last seen>
Verdict: <TP | BTP | FP | Undetermined>, confidence <h/m/l>
Priority: P<n>

What happened:
<2-4 sentences>

Entities:
- Users: <ids>
- Hosts/devices: <ids>
- Cloud resources/apps: <ids>
- Indicators (defanged): <list>

Key evidence:
1. <tool> <event id> <UTC>: <fact>
2. ...

MITRE ATT&CK: <ids>

Actions taken: <card IDs and results, or "none">
Recommended next steps: <list>
```

**Labels:** `soc-triage`, `<source-tool>`, `<verdict>`

Never paste secrets, raw attacker payloads or unredacted personal data into a
ticket. Link to the evidence in the source tool instead.
