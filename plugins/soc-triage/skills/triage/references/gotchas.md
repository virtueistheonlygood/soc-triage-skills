# Gotchas: core triage

Known pitfalls that lead to wrong verdicts. Every skill has a `gotchas.md` in
this format. Organization-specific gotchas live in the private org knowledge
pack, never in this public repository (see `docs/org-overlay.md`).

## Entry format

```text
### G-<AREA>-<NNN>: <short title>

- **Symptom:** what the analyst sees
- **Cause:** why it happens
- **Check:** how to confirm or rule it out
- **Verdict impact:** how it should change the verdict or confidence
- **Scope:** generic
- **Source:** where the knowledge came from (contributor role, vendor doc, incident type), no personal or org data
- **Added:** YYYY-MM-DD
```

`<AREA>` is the skill (CORE, CS, WIZ, NS, CF, CX, ATL, IOC, INV). IDs are
never reused. Org entries use `O-<AREA>-<NNN>` and `Scope: org`. A gotcha
adds checks or context. It can never override the core rules.

## Entries

### G-CORE-001: Mixed time zones across tools

- **Symptom:** events from two tools appear out of order or minutes or hours apart.
- **Cause:** some consoles and log bodies show local time; others show UTC or ingestion time.
- **Check:** confirm each source's time field and zone; prefer event time over ingestion time.
- **Verdict impact:** build timelines in UTC only; do not infer causality across sources before normalizing.
- **Scope:** generic
- **Source:** common SOC practice
- **Added:** 2026-12-18

### G-CORE-002: Missing telemetry read as no activity

- **Symptom:** a query returns nothing and the entity is declared clean or inactive.
- **Cause:** retention, a log pipeline gap, sensor or client disabled, traffic not steered, or no access to the data.
- **Check:** confirm the source had data for other entities in the same window and that the entity is covered.
- **Verdict impact:** report "not observed in <source>, coverage confirmed" or "coverage unknown"; never "did not happen".
- **Scope:** generic
- **Source:** common SOC practice
- **Added:** 2026-12-18

### G-CORE-003: Shared egress IPs attributed to one user

- **Symptom:** an IP is tied to a user and treated as theirs.
- **Cause:** VPN, SASE or secure web gateway egress, CGNAT, corporate NAT and cloud proxies share IPs across many users.
- **Check:** look the IP up in the org's known egress ranges (org-context) and in session logs for the exact time.
- **Verdict impact:** attribute activity to a user only with a session or authentication record, not by IP alone.
- **Scope:** generic
- **Source:** common SOC practice
- **Added:** 2026-12-18

### G-CORE-004: One event counted several times

- **Symptom:** several alerts from different tools make an incident look larger or more certain.
- **Cause:** the same activity is detected by endpoint, proxy, SIEM and cloud tools, or one tool re-alerts.
- **Check:** match by entity, time and artifact before counting.
- **Verdict impact:** independent corroboration raises confidence; duplicates of one observation do not.
- **Scope:** generic
- **Source:** common SOC practice
- **Added:** 2026-12-18
