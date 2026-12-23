# Asset inventory queries

The tools take structured filters, not a query language. All values are
placeholders. Use exact identifiers from the alert.

| Question | Tool and filter | Window | Limit |
| --- | --- | --- | --- |
| Which asset is this hostname? | `search_assets` `hostname = "WS-EXAMPLE-101"` | current | 5 |
| Which asset held this IP at alert time? | `get_ip_history` `ip = "203.0.113.25"`, `from`/`to` = alert time ± 1 h | 2 h | 10 |
| Full record | `get_asset` `asset_id = "AST-000123"` | current | 1 |
| Other assets of the same owner and tier | `search_assets` `owner_team = "<team>"`, `tier = 1` | current | 50 |
| Assets for a cloud resource | `search_assets` `cloud_resource_id = "res-example-0001"` | current | 5 |

## Field notes

- `tier`: 1 is business critical, 4 is lab. `crown_jewel` is a separate
  flag and wins over tier.
- `last_verified`: when the owner last confirmed the record. Older than 90
  days means stale.
- `expected_users` holds groups, not people; resolve membership in the IdP.
