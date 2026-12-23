# Escalation

Draft for the analyst to send. Sending it is a state change and needs the
analyst's approval. Escalation contacts come from org-context.

```text
ESCALATION - P<n> - <case-id>
To: <role or team from org-context>

Bottom line: <one sentence: what is happening and what decision is needed>

Status: <ongoing | contained | unknown>
Scope so far: <n users, n hosts, n resources; list key ones>
Earliest known activity (UTC): <timestamp>
Confidence: <h/m/l>, because <reason>

Evidence (top 3):
1. <tool> <event id> <UTC>: <fact>
2. ...
3. ...

Actions taken: <card IDs and results>
Actions awaiting approval: <card IDs, what they do, impact>
Decision needed from you: <specific ask, e.g. approve containment of 3 hosts>

Next update: <time UTC>
Case: <link or ID>
```
