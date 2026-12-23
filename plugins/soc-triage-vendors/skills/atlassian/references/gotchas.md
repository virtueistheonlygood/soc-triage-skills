# Gotchas: Atlassian

Format: the gotcha format in the core `soc-triage:triage` skill (`references/gotchas.md`).

## Entries

### G-ATL-001: Not found may mean no access

- **Symptom:** an issue or page referenced in an alert cannot be found.
- **Cause:** the MCP server acts with the analyst's permissions; restricted content is invisible.
- **Check:** ask an admin or the content owner to confirm existence and permissions.
- **Verdict impact:** report "not visible to the analyst", not "does not exist".
- **Scope:** generic
- **Source:** vendor documentation
- **Added:** 2026-12-18

### G-ATL-002: Display names are not identities

- **Symptom:** activity is attributed by display name.
- **Cause:** display names are not unique and users can change them.
- **Check:** pivot on the account ID and its managed email.
- **Verdict impact:** cite account IDs in evidence.
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18

### G-ATL-003: Audit history is limited by plan and forwarding

- **Symptom:** the audit trail stops before the period of interest.
- **Cause:** audit retention depends on the subscription; the SIEM only has what was forwarded since the integration began.
- **Check:** the earliest audit record available in each source.
- **Verdict impact:** state the audit coverage window (G-CORE-002).
- **Scope:** generic
- **Source:** vendor documentation
- **Added:** 2026-12-18

### G-ATL-004: A public link event is not current exposure

- **Symptom:** a "public link enabled" event is treated as an ongoing leak, or ignored.
- **Cause:** links can be disabled later, or blocked by a site or space setting.
- **Check:** current public link status and page analytics for external views.
- **Verdict impact:** report both when it was exposed and whether it still is.
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18
