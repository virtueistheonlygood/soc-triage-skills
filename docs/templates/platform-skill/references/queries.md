# <Platform> query library

All values below are placeholders. Every query has a time window and a limit
(default 100). Show the query to the analyst with the results. Use exact
matches on normalized values; never paste attacker-supplied text into a
free-text search.

Query language: TODO name and a one-line note on its operators, or "none:
the MCP tools take structured filters".

| Question | Query or filter | Window | Limit |
| --- | --- | --- | --- |
| Records for this entity | TODO `<field> = '<entity>'` | last 7 days | 100 |
| Same indicator anywhere | TODO | last 30 days | 100 |
| Same rule across entities | TODO | last 24 h | 100 |
| Count by entity before sampling | TODO aggregate | last 7 days | 20 groups |

## Field notes

- TODO fields whose names or meaning surprise people (time fields in local
  time, IDs that change, fields that are empty unless a feature is on).
