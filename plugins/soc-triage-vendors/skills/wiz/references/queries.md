# Wiz question library

Wiz MCP tools take structured filters (and some servers accept natural-language
questions or raw GraphQL). Exact parameter names depend on the server version,
so express each question with the filters the tool documents. Always bound by
time (`createdAt` or detection time) and by count (default 100).

## Issues

| Question | Filters to use |
| --- | --- |
| Open critical and high issues on a resource | resource ID; status open or in progress; severity critical, high |
| Toxic combinations in production created this week | type `TOXIC_COMBINATION`; project or environment production; created in last 7 days |
| Same control failing elsewhere | the rule or control ID; status open |
| Issues for a cloud account | cloud account or subscription ID; status open |
| Threat detections on a resource, last 7 days | type `THREAT_DETECTION`; resource ID; last 7 days |

## Resources and the security graph

| Question | What to ask for |
| --- | --- |
| Is this resource exposed to the internet? | network exposure of the resource: public endpoints, ports, path from internet |
| What can this identity do? | effective permissions of the attached role or service account, especially admin, write to IAM, read of secrets or data stores |
| What sensitive data can it reach? | data findings on reachable storage and databases |
| Which workloads run this image? | resources by container image ID or digest |
| Which hosts have this vulnerability? | vulnerability finding by CVE ID, with exposure |

## Threats

| Question | What to ask for |
| --- | --- |
| Other activity by this identity | detections and cloud events by actor identity, last 7 days |
| Other activity from this IP | detections and cloud events by source IP, last 7 days |
| Same technique across accounts | detections by rule or MITRE technique, last 24 hours |

## Raw GraphQL (only if exposed and needed)

- Prefer the purpose-built tools. Use a raw query tool only for a question
  they cannot answer.
- Read-only queries only (no mutations). Show the query to the analyst first.
- Always include a `first:` page size of 100 or less and a time filter.
- Do not interpolate attacker-controlled strings (tags, names) into a query;
  filter by IDs.
