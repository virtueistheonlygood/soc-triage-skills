# Severity and priority

If `~/.config/soc-triage/org-context.md` defines priorities and SLAs, use those
and ignore this file's defaults.

## Default matrix

Priority = impact x confidence that the activity is malicious.

| Impact \ Confidence | High | Medium | Low |
| --- | --- | --- | --- |
| **High** | P1 | P1 | P2 |
| **Medium** | P2 | P3 | P3 |
| **Low** | P3 | P4 | P4 |

## Impact

- **High**: privileged, executive or break-glass identity; crown-jewel asset
  or data (production, customer data, secrets, source code, finance); security
  tooling; more than one host or account; external exposure of sensitive data.
- **Medium**: a standard user or workstation, a non-production cloud resource
  with a path to production, internal data.
- **Low**: an isolated, non-production asset with no sensitive data and no
  path to anything that matters.

## Always P1, whatever the matrix says

- Ransomware behavior or mass file encryption or deletion.
- Confirmed exfiltration of sensitive data, or one in progress.
- Compromise of an administrator, identity provider, CI/CD, or security tool.
- Tampering with EDR, logging or detections.
- Actively exploited, internet-exposed critical vulnerability on a reachable
  asset with evidence of exploitation.

## Downgrade checks

Lower priority only with evidence, and say which:

- documented authorization (change ticket, pentest letter, owner confirmation);
- the action was blocked or prevented and no follow-on activity exists;
- the asset is a known sandbox or detonation environment.
