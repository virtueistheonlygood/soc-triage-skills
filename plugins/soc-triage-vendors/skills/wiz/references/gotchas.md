# Gotchas: Wiz

Format: the gotcha format in the core `soc-triage:triage` skill (`references/gotchas.md`).

## Entries

### G-WIZ-001: Resolved does not mean remediated

- **Symptom:** an issue shows as resolved and is treated as fixed.
- **Cause:** issues also resolve when the resource is deleted, the rule changes, or the scan no longer sees it.
- **Check:** read the resolution reason and confirm the resource state now.
- **Verdict impact:** a deleted resource may still have been exploited before deletion; check activity in its lifetime.
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18

### G-WIZ-002: Computed exposure versus actual reachability

- **Symptom:** a resource is reported as publicly exposed, or not exposed.
- **Cause:** exposure is computed from network configuration; WAFs, proxies, host firewalls or unlisted paths can change real reachability.
- **Check:** confirm the exposure path and whether logs show external connections.
- **Verdict impact:** treat computed exposure as a strong hint; cite traffic evidence for "was reached".
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18

### G-WIZ-003: Stale scan data

- **Symptom:** a vulnerability or secret finding does not match the running workload.
- **Cause:** findings reflect the last scan; workloads, images and autoscaled instances change between scans.
- **Check:** compare the finding's last-seen time with the resource's current image or version.
- **Verdict impact:** state the scan time with the finding.
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18
