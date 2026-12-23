# Gotchas: asset inventory

Same entry format as the public plugin's gotchas, with `O-` IDs and
`Scope: org`.

## Entries

### O-ASSET-001: Reused IPs point at the wrong asset

- **Symptom:** an IP from an alert resolves to an asset that has nothing to do with the activity.
- **Cause:** DHCP and cloud IPs are reassigned; a current lookup returns today's holder.
- **Check:** use `get_ip_history` for the alert's timestamp, not `search_assets` by IP.
- **Verdict impact:** never attribute activity to an asset from a current IP lookup alone.
- **Scope:** org
- **Source:** SOC analyst, recurring triage error
- **Added:** 2026-12-21

### O-ASSET-002: Lab tier is not a free pass

- **Symptom:** an alert on a tier 4 (lab) asset is closed as low impact.
- **Cause:** lab hosts often share credentials or networks with production and are patched less.
- **Check:** look for shared service accounts, VPN or peering to production, and logons by privileged users.
- **Verdict impact:** tier lowers impact only when isolation is confirmed by evidence.
- **Scope:** org
- **Source:** incident review, lateral movement from a lab host
- **Added:** 2026-12-21
