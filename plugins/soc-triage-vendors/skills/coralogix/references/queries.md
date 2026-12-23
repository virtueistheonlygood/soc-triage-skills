# Coralogix DataPrime query library

DataPrime pipelines start with a source and chain commands with `|`. Common
keypaths: `$d` user data fields, `$l` labels (for example
`$l.applicationname`, `$l.subsystemname`), `$m` metadata (for example
`$m.severity`, `$m.timestamp`). Field names below are placeholders: discover
the real ones first, and check command syntax with the server's DataPrime
reference tools. Always pass a start and end time to the query tool and keep a
limit.

## Patterns

```text
# Everything an IP did in one application (sample)
source logs
| filter $l.applicationname == '<app>'
| filter $d.<client_ip_field> == '<ip>'
| limit 100
```

```text
# Activity of a user, counted by action
source logs
| filter $d.<user_field> == '<user>'
| groupby $l.applicationname, $d.<action_field> aggregate count() as events
| orderby events desc
| limit 100
```

```text
# Did requests from a source reach the app, and what did it return?
source logs
| filter $l.applicationname == '<app>' && $d.<client_ip_field> == '<ip>'
| groupby $d.<path_field>, $d.<status_field> aggregate count() as hits
| orderby hits desc
| limit 100
```

```text
# Authentication failures followed by success for one account (IdP or app logs)
source logs
| filter $l.subsystemname == '<idp_or_auth_subsystem>'
| filter $d.<user_field> == '<user>'
| groupby $d.<result_field>, $d.<source_ip_field> aggregate count() as attempts
| limit 100
```

```text
# Indicator sweep across log sources (exact match, bounded)
source logs
| filter $d.<domain_field> == '<domain>' || $d.<url_host_field> == '<domain>'
| groupby $l.applicationname, $l.subsystemname aggregate count() as hits
| limit 100
```

```text
# Volume over time for an entity (spot bursts)
source logs
| filter $d.<user_field> == '<user>'
| groupby $m.timestamp / 10m as bucket aggregate count() as events
| orderby bucket
| limit 500
```

## Hygiene

- Filter on labels (application, subsystem) before data fields.
- Prefer exact equality on normalized values. If a free-text search is truly
  needed, scope it to one application and a short window.
- Never paste attacker-supplied strings into a query unescaped.
- Record every query, window and result count for the case note.
- If a query fails, read the server's error and fix the query; do not retry
  the same query in a loop.
