# Gotchas: IoC handling

Format: [../../triage/references/gotchas.md](../../triage/references/gotchas.md).

## Entries

### G-IOC-001: Shared infrastructure indicators

- **Symptom:** an IP or domain matches threat intelligence and many internal hits appear.
- **Cause:** CDNs, cloud hosting, URL shorteners and shared mail services carry both malicious and normal traffic.
- **Check:** ownership and hosting type of the indicator; whether hits share the full URL, path or host header, not only the IP.
- **Verdict impact:** treat such matches as low fidelity until a more specific artifact matches.
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18

### G-IOC-002: Aged indicators

- **Symptom:** a months-old indicator matches current traffic.
- **Cause:** domains expire and are re-registered; IPs are reassigned.
- **Check:** first-seen and last-seen dates in the intelligence source and current registration or hosting.
- **Verdict impact:** weigh the age of the indicator; a match outside its active window is weak.
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18
