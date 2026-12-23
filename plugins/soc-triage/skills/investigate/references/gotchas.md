# Gotchas: investigations

Format: [../../triage/references/gotchas.md](../../triage/references/gotchas.md).

## Entries

### G-INV-001: Anchoring on the first hypothesis

- **Symptom:** every new fact is read as support for the initial theory.
- **Cause:** the first alert frames the case.
- **Check:** at each checkpoint, write one alternative explanation and the evidence that would separate the two.
- **Verdict impact:** confidence comes from ruling out alternatives, not from volume of supporting events.
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18

### G-INV-002: Service and shared accounts

- **Symptom:** an account's activity looks like lateral movement or impossible travel.
- **Cause:** service, automation and shared accounts run from many hosts and regions.
- **Check:** the account type, its owner and its normal hosts and schedules over a longer baseline.
- **Verdict impact:** compare with the account's own baseline, not a human user's.
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18
