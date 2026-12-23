# Gotchas: Coralogix

Format: the gotcha format in the core `soc-triage:triage` skill (`references/gotchas.md`).

## Entries

### G-CX-001: Unparsed logs miss field filters

- **Symptom:** a field filter returns nothing although the events exist.
- **Cause:** the log was not parsed into fields (format change, parsing rule mismatch), so the value is only in the text body.
- **Check:** sample raw events for the application and compare with the fields listed by field discovery.
- **Verdict impact:** a zero from a field filter is not absence until parsing is confirmed.
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18

### G-CX-002: Data in a lower storage tier

- **Symptom:** older or low-priority logs seem missing.
- **Cause:** TCO policies route some data to lower tiers or archive, which default queries may not search.
- **Check:** which tier the application's logs go to and query that tier explicitly if needed.
- **Verdict impact:** name the tiers searched in the case note.
- **Scope:** generic
- **Source:** vendor documentation
- **Added:** 2026-12-18

### G-CX-003: Event time versus ingestion time

- **Symptom:** events land in the wrong window or appear late.
- **Cause:** delayed shipping or a timestamp field not mapped, so ingestion time is used.
- **Check:** compare the timestamp in the body with the record's timestamp.
- **Verdict impact:** widen the window around boundaries; build timelines from event time (G-CORE-001).
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18
