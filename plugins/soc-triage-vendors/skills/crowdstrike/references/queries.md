# CrowdStrike query library

All values below are placeholders. Always include a time bound and a limit
(default 100). Show the query to the analyst with the results.

## FQL: alerts and detections

FQL operators: `:` equals, `!` not, `>` `>=` `<` `<=` compare, `~` text match
(case-insensitive), `*` wildcard, `+` AND, `,` OR, `()` grouping.
Relative time: `'now-24h'`, `'now-7d'`. Timestamp and array fields do not
accept wildcards. When the MCP server exposes an FQL guide as a resource
(for example `falcon://detections/search/fql-guide` in `falcon-mcp`), read it
for the full field list.

| Question | Filter |
| --- | --- |
| Alerts on this host, last 7 days | `device.device_id:'<device_id>'+created_timestamp:>'now-7d'` |
| Alerts for this user, last 7 days | `user_name:'<user>'+created_timestamp:>'now-7d'` |
| Same hash anywhere, last 30 days | `sha256:'<sha256>'+created_timestamp:>'now-30d'` |
| Alerts in the same group | `aggregate_id:'<aggregate_id>'` |
| Same technique across hosts, last 24 h | `technique_id:'<Txxxx>'+created_timestamp:>'now-24h'` |
| New high and critical endpoint alerts | `status:'new'+product:'epp'+severity_name:'High',severity_name:'Critical'` |
| Identity alerts for an account | `product:'idp'+user_name:'<user>'+created_timestamp:>'now-7d'` |
| Unassigned critical alerts, last 24 h | `assigned_to_name:!'*'+severity_name:'Critical'+created_timestamp:>'now-24h'` |
| Command line contains a term | `cmdline:~'<term>'+created_timestamp:>'now-7d'` |
| Alerts carrying an indicator (IoC sweep), last 30 days | `ioc_values:'<normalized ioc>'+created_timestamp:>'now-30d'` |

Sort by `created_timestamp.desc` unless there is a reason not to.

## FQL: hosts

| Question | Filter |
| --- | --- |
| Host by name | `hostname:'<hostname>'` |
| Hosts seen from an external IP | `external_ip:'<ip>'` |
| Hosts not seen for 7 days | `last_seen:<'now-7d'` |

## CQL hunting (NG-SIEM / event search)

Only if the analyst's server exposes event search. Field and event names
follow Falcon sensor telemetry; confirm them against your tenant's data
before relying on a result. Always bound the time range in the tool call.

```text
// Child processes of a suspicious process on one host
#event_simpleName=ProcessRollup2 aid=<aid> ParentBaseFileName=/<parent>/i
| table([@timestamp, ComputerName, UserName, ImageFileName, CommandLine, SHA256HashData])
| head(100)
```

```text
// DNS requests from a host around the alert
#event_simpleName=DnsRequest aid=<aid>
| groupBy([DomainName], function=count())
| sort(_count, order=desc) | head(100)
```

```text
// Outbound connections from a host
#event_simpleName=NetworkConnectIP4 aid=<aid>
| groupBy([RemoteAddressIP4, RemotePort], function=count())
| sort(_count, order=desc) | head(100)
```

```text
// Prevalence of a hash across the estate
#event_simpleName=ProcessRollup2 SHA256HashData=<sha256>
| groupBy([ComputerName], function=count()) | head(100)
```

```text
// Logons by a user across hosts
#event_simpleName=UserLogon UserName=/<user>/i
| groupBy([ComputerName, LogonType], function=count()) | head(100)
```

Never paste attacker-controlled strings into a query unescaped. Use exact
match on IDs and hashes rather than free text from the alert where possible.
