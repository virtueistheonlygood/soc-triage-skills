# Cloudflare query library

All values are placeholders. Every query has a time filter and a limit.
Confirm dataset and field names with the docs tool or GraphQL schema
introspection before relying on a result; Cloudflare adds and renames
datasets over time. Show each query or code snippet before running it.

## GraphQL: security events on a zone

```graphql
query SecurityEvents($zoneTag: string, $start: Time, $end: Time) {
  viewer {
    zones(filter: { zoneTag: $zoneTag }) {
      firewallEventsAdaptive(
        filter: { datetime_geq: $start, datetime_leq: $end, clientIP: "<ip>" }
        limit: 100
        orderBy: [datetime_DESC]
      ) {
        datetime action source ruleId rayName
        clientIP clientAsn clientCountryName
        clientRequestHTTPHost clientRequestPath clientRequestQuery
        userAgent edgeResponseStatus
      }
    }
  }
}
```

Useful variations (change the filter):

| Question | Filter |
| --- | --- |
| Everything from one IP | `clientIP: "<ip>"` |
| One rule's hits | `ruleId: "<rule-id>"` |
| One path under attack | `clientRequestPath: "<path>"` |
| Only requests that were allowed or logged | `action_in: ["log", "skip", "allow"]` (validate operator) |
| A single request | `rayName: "<ray-id>"` |

For volume and top-N, use the `...AdaptiveGroups` variant of the dataset with
`count` and `dimensions` (for example top `clientIP`, `clientRequestPath`,
`ruleId`).

## HTTP requests that reached the origin

Use the zone's HTTP requests dataset (adaptive groups) filtered by client IP
or path to see edge and origin status codes for requests that were not
blocked. Then check the app's own logs in Coralogix for the same window.

## Zero Trust (account level)

- Gateway DNS, HTTP and network activity and Access login events are available
  as account-level GraphQL datasets and, for full records, through Logpush to
  your SIEM. Filter by user email, device, destination (query name, host or
  IP) and decision; aggregate first, then drill down.
- Access authentication logs are also available from the Access logs API
  endpoint for the account.

## Account audit logs

Read the account audit log with a time window and, when known, the actor
(user email or token) or the resource type. Look for the high-risk change
types in alert-types.md.

## Code-mode safety (Cloudflare API MCP server)

- Only `GET` requests and GraphQL `query` operations. No `POST`, `PUT`,
  `PATCH` or `DELETE` to configuration endpoints, and no GraphQL mutations.
- Explicit account or zone ID, time window and page limit in the code.
- No loops that page without a cap; stop at 5 pages.
- Do not interpolate attacker-controlled strings into code; pass them as
  data in filters.
