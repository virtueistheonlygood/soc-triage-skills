# Netskope query library

Netskope event searches take a JQL-style filter, an event type, a start and
end time, and a limit. Field names are case-sensitive and differ by event type;
validate fields with the server's field discovery tools before relying on a
query. Always set `starttime` and `endtime`, keep raw queries to a small limit
(10 to 100), and use group-by aggregation for counts.

| Question | Event type | Filter (validate field names) |
| --- | --- | --- |
| All alerts for a user, last 7 days | alert | `user eq '<user>'` |
| DLP alerts for a user | alert | `user eq '<user>' and alert_type eq 'DLP'` |
| What the user did in an app, around the alert | application | `user eq '<user>' and app eq '<app>'` |
| Uploads by a user to personal instances | application | `user eq '<user>' and activity eq 'Upload'` (then check instance) |
| Who else used this app instance | application | `app eq '<app>' and instance_id eq '<instance>'` |
| Visits to a domain | page | `domain eq '<domain>'` (or `site`) |
| Referrer chain for a malicious site visit | page | `user eq '<user>'` with a narrow window around the visit |
| Traffic to an IP | network | `dstip eq '<ip>'` |
| Files by hash | alert or application | `sha256 eq '<hash>'` or `md5 eq '<hash>'` |
| Blocked actions for a user | application | `user eq '<user>' and action eq 'block'` |
| Endpoint DLP (USB, file copy) for a user | epdlp | `user eq '<user>'` |
| Admin changes in the tenant | audit | narrow window; filter by admin user if known |

Prefer exact equality on normalized values (user principal names, hashes,
domains). Never paste attacker-supplied strings (file names, page titles)
unescaped into a filter.
