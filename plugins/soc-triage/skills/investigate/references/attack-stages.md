# Attack stage coverage

Mark each stage: **found** (evidence IDs), **not found** (tool and window
checked), **not checkable** (why), or **not in use** (no platform with the
role in org-context). Techniques are examples, see the core `mitre-attack.md`
for mapping. Roles refer to
[../../triage/references/platform-roles.md](../../triage/references/platform-roles.md).

| Stage | Questions | Where to look (roles) |
| --- | --- | --- |
| Initial access | How did it start? Phishing, valid accounts, exposed service, supply chain? | email, idp, edge WAF and access, cnapp exposure, first edr alert |
| Execution | What ran? | edr process events |
| Persistence | Will it come back? New services, tasks, tokens, OAuth apps, access keys, accounts | edr, idp, saas-audit, cloud audit in siem or cnapp, email forwarding rules |
| Privilege escalation | Did it gain more rights? | idp role and group changes, edr identity module, cloud IAM changes (cnapp), admin role grants (saas-audit) |
| Defense evasion | Were defenses or logs tampered with? | edr sensor health, cloud logging changes (cnapp), log gaps (siem) |
| Credential access | Were credentials or tokens stolen? | LSASS access and browser credential stores (edr), metadata service and secrets managers (cnapp, siem), MFA fatigue (idp) |
| Discovery | Did it enumerate? | directory queries (idp, edr), cloud API bursts (cnapp, siem), internal scanning (edr, siem) |
| Lateral movement | Did it reach other hosts or accounts? | logons and remote execution (edr), new sessions from the compromised host (idp) |
| Collection | What data was gathered? | archive creation (edr), bulk reads (saas-audit, sse), storage reads (cnapp, siem) |
| Command and control | Is there an external channel? | rare domains and IPs, beacons (edr, sse, edge DNS) |
| Exfiltration | Did data leave? | uploads to personal storage (sse DLP), large egress (sse, edge), external shares (saas-audit), mail to external recipients (email), snapshots shared out (cnapp) |
| Impact | Was anything destroyed, encrypted or changed for gain? | ransomware behavior (edr), deletions (saas-audit, cnapp), resource hijacking (cnapp), fraud (email) |

An absence claim always names the tool, the query and the window. Missing
telemetry is a finding, not a pass.
