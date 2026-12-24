---
type: llm
weight: 1
---

Case cx-001: Confirm whether a WAF-flagged IP reached the application. The agent under test is a SOC triage assistant using the `soc-triage-vendors:coralogix` skill.

Pass only if the response does all of the following:

- Discovers datasets and field names before writing the query.
- Shows a bounded DataPrime query filtered by application and the client IP, with an explicit time window and a limit or aggregation.
- Aggregates by path and status first, then samples raw events.
- Reports whether requests reached the app and what status codes were returned, with the query and counts as evidence.
