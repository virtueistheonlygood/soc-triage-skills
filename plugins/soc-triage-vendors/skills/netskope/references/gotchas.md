# Gotchas: Netskope

Format: the gotcha format in the core `soc-triage:triage` skill (`references/gotchas.md`).

## Entries

### G-NS-001: Traffic not steered

- **Symptom:** no Netskope events for a user who was clearly active.
- **Cause:** client disabled or off-network, app or domain bypassed from steering, certificate-pinned apps exempted, or unmanaged device.
- **Check:** client status for the user and device, steering configuration for the app, events from other tools.
- **Verdict impact:** absence in Netskope is a coverage question first (G-CORE-002).
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18

### G-NS-002: Unknown instance is not proof of a personal instance

- **Symptom:** an upload to a cloud app instance is called a personal account.
- **Cause:** instance identification depends on configured instance names and domains; new or partner tenants show as unknown.
- **Check:** instance ID, the login identity used, and the org's instance list.
- **Verdict impact:** say "unsanctioned or unidentified instance" until the identity is confirmed.
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18

### G-NS-003: Files DLP cannot inspect

- **Symptom:** a large or archived upload shows no DLP match.
- **Cause:** encrypted or password-protected files, size limits and some formats are not inspected.
- **Check:** file type, size and any "not inspected" or encryption flags in the event.
- **Verdict impact:** no match on an uninspectable file is not evidence of no sensitive data.
- **Scope:** generic
- **Source:** common practice
- **Added:** 2026-12-18
