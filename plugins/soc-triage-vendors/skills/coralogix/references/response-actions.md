# Coralogix response actions

Every action here is **APPROVAL REQUIRED** (core response gate).

| Action | Propose when | Impact | Rollback |
| --- | --- | --- | --- |
| Update a case (status, assignee, comment) | Analyst wants Coralogix to reflect the investigation | Visible to the team; affects metrics | Restore previous values |

## Recommend only (a human performs these)

- creating, changing, muting or deleting alert definitions or schedulers;
- parsing rules, data enrichments, events-to-metrics, TCO and quota policies
  (these change what data is kept and visible);
- integrations and fleet configuration;
- roles and permissions;
- dashboards and saved views (low risk, but still a change on behalf of the
  analyst; offer the definition instead).

A new detection idea is delivered as a proposed alert definition (query,
threshold, rationale, expected false positives) for the detection team.
