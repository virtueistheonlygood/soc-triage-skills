# Gotchas: CrowdStrike

Format: the gotcha format in the core `soc-triage:triage` skill (`references/gotchas.md`).

## Entries

### G-CS-001: Severity is not outcome

- **Symptom:** a critical detection is treated as a confirmed compromise, or a low one is dismissed.
- **Cause:** severity reflects the technique; the prevention action (blocked, killed, quarantined, detect only) shows what actually happened.
- **Check:** read the pattern disposition and whether the process ran to completion; look for follow-on activity.
- **Verdict impact:** report technique severity and outcome separately; a blocked action still needs root cause.
- **Scope:** generic
- **Source:** vendor documentation and common practice
- **Added:** 2026-12-18

### G-CS-002: Pivoting by hostname after reimage or rename

- **Symptom:** a host's history looks empty or mixes two machines.
- **Cause:** hostnames are reused or changed; the sensor agent ID (AID) changes after reinstall or reimage.
- **Check:** pivot by AID and confirm first-seen and last-seen dates; search older AIDs for the same hostname.
- **Verdict impact:** state which AIDs were reviewed; do not conclude "no prior activity" from one AID.
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18

### G-CS-003: Reduced telemetry from the sensor

- **Symptom:** gaps in process or network events for a host.
- **Cause:** sensor in reduced functionality mode, offline, outdated, or recently contained or uninstalled.
- **Check:** host details: sensor version, status, last seen, containment state.
- **Verdict impact:** missing events on such hosts are coverage gaps (G-CORE-002); sensor tampering is its own finding.
- **Scope:** generic
- **Source:** vendor documentation
- **Added:** 2026-12-18

### G-CS-004: Long-lived parents hide the real origin

- **Symptom:** the parent is a service host, shell or management agent, so the tree looks benign.
- **Cause:** many processes descend from generic parents; the meaningful origin is further up or in a scheduled task or remote session.
- **Check:** go up to the grandparent, compare command lines, and check logon type and session for the user.
- **Verdict impact:** do not mark benign from the parent name alone.
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18
