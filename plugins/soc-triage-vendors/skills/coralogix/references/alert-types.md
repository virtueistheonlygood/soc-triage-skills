# Coralogix alerts in SOC use

Coralogix alerts are defined by your teams, so "alert types" are patterns of
definition rather than vendor categories.

## Standard (match) alerts on security logs

- **Means:** one or more events matched a query (for example an admin action,
  an auth failure pattern, a forbidden API call).
- **Decisive checks:** read the definition's query and confirm the matched
  events really meet the intent (parsing errors and field renames cause false
  positives); entity history over 7 to 30 days; corroboration in the source
  system's own tool.

## Threshold and ratio alerts

- **Means:** a count or ratio crossed a threshold (failed logins per user,
  4xx/5xx per client, data volume per user).
- **Decisive checks:** whether one entity or many drove it; the baseline for
  the same hour and weekday; whether the burst ended in a success (login,
  download) that matters.

## New value and unique count alerts

- **Means:** a never-seen value appeared (new country for a user, new admin,
  new process) or distinct counts spiked.
- **Decisive checks:** whether the new value is explained by evidence (travel,
  onboarding, deployment); what the entity did right after.

## Flow and correlation alerts

- **Means:** a sequence of alerts fired in order.
- **Decisive checks:** verify each step in the underlying logs; one weak step
  breaks the chain.

## Log gaps (visibility)

- A sudden drop in log volume from a source during an incident can mean
  tampering, an outage, or a parsing change. Treat as a finding and check the
  source host or integration status. Never adjust parsing rules or TCO policies
  during triage.
