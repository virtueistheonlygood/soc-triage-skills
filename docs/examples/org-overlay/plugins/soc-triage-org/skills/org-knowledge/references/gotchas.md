# Org gotchas

Same entry format as the public plugin's gotchas, with `O-` IDs and
`Scope: org`. Link to a public `G-` entry when the lesson is generic.

## Entries

### O-CS-001: Build agents run encoded PowerShell

- **Symptom:** encoded PowerShell detections on build hosts.
- **Cause:** the CI system wraps deployment scripts in encoded commands.
- **Check:** host in the build host group, parent is the CI agent service, script hash in the release pipeline log.
- **Verdict impact:** if all match, likely benign; still check for network connections outside the artifact repository. Related: G-CS-004.
- **Scope:** org
- **Source:** SOC analyst, platform team confirmation
- **Added:** 2026-12-18
