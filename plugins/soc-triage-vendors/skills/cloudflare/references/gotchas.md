# Gotchas: Cloudflare

Format: the gotcha format in the core `soc-triage:triage` skill (`references/gotchas.md`).

## Entries

### G-CF-001: Logged or challenged is not blocked

- **Symptom:** a WAF match is assumed to have stopped the attack.
- **Cause:** rules can log, skip or challenge; solved challenges pass to the origin.
- **Check:** the action and outcome per request; whether a challenge was solved.
- **Verdict impact:** for anything other than block, confirm in origin or app logs what the request returned.
- **Scope:** generic
- **Source:** vendor documentation
- **Added:** 2026-12-18

### G-CF-002: Sampled analytics

- **Symptom:** counts differ between queries or from origin logs.
- **Cause:** some analytics datasets are sampled; numbers are estimates.
- **Check:** whether the dataset is sampled and the sample interval in the result.
- **Verdict impact:** quote counts as approximate; use raw logs (Logpush in the SIEM) for exact figures.
- **Scope:** generic
- **Source:** vendor documentation
- **Added:** 2026-12-18

### G-CF-003: Direct-to-origin traffic is invisible to Cloudflare

- **Symptom:** the origin shows attack traffic that Cloudflare never logged.
- **Cause:** the origin IP is reachable directly, bypassing the proxy.
- **Check:** origin logs for client IPs that are not Cloudflare edge addresses.
- **Verdict impact:** report origin exposure as its own finding; Cloudflare logs cannot clear it.
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18
