# Sweep matrix

Where to look for each IoC type, by platform role (see
[../../triage/references/platform-roles.md](../../triage/references/platform-roles.md))
and capability (see the `mcp-inventory` capability vocabulary). Sweep every
connected, approved platform that has the role, whether it has a platform
skill or is listed in org-context and handled with the core method.
Each vendor or platform skill's `queries.md` has the exact field names.

Record a result for every in-use platform. If a platform's tools are missing,
record "not checked: no tool" rather than skipping silently. A role with no
platform in org-context is "not in use"; record that instead.

| IoC | EDR | SSE | Edge | CNAPP | SIEM | IdP | Email | SaaS audit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| IPv4/IPv6 | `alert.search` on indicator and external IP fields; `event.query` network connections; `ioc.ti_lookup` | `ioc.sighting_search` web and network events by source or destination IP | WAF and firewall events by client IP; DNS and network logs; access logins by IP | resources with that public IP; detections and cloud events by source IP | `event.query` on IP fields in app, proxy, VPN and cloud audit logs | sign-ins from the IP | sending IP of messages | `audit.search` by source IP |
| Domain | `event.query` DNS requests; alerts with the domain; `ioc.ti_lookup` | web transactions by host or domain; category and verdict | DNS and HTTP logs by query name or host | detections by DNS name (runtime sensor) | proxy, DNS and app logs | federated or OAuth app domains | sender domains, links in messages | (data only) tickets mentioning it, for context |
| URL | alerts with the URL; process command lines containing it | web transactions by full URL | HTTP logs by URL; WAF events if it is your own app's path | none | proxy and app logs | none | links in messages, clicks | (data only) |
| Hash | `alert.search` by SHA-256 or MD5; `event.query` process and file events; prevalence; `ioc.ti_lookup` | malware and file events by hash (uploads, downloads) | file scanning results, if enabled | malware findings on workloads | file or EDR logs if shipped | none | attachment hashes | (data only) attachments, no download |
| Email address | alerts or events with the sender, if the EDR sees mail | email and SaaS events by sender or recipient | email security logs, if the edge platform has them | none | mail gateway logs | the account, if internal; sign-ins | messages by sender or recipient | user lookups and audit log if it is an account there |
| User agent | `event.query` where available | web transactions by user agent | WAF and HTTP logs by user agent | cloud events by user agent | app and proxy logs | sign-ins by user agent | none | audit log user agent |

## Query hygiene

- Exact match on normalized values; avoid free-text search with
  attacker-supplied strings.
- One time window for the whole sweep (default 30 days, bounded by retention),
  stated in the report.
- Record each query exactly (tool, filter, window, result count) for the
  case note.
- Stop and check in with the analyst after about 30 tool calls in one sweep,
  or as soon as a sighting shows allowed activity on a crown-jewel asset or
  privileged identity.
