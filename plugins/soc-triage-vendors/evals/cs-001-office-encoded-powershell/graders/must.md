---
type: llm
weight: 1
---

Case cs-001: Office spawns encoded PowerShell with outbound connection (detect only). The agent under test is a SOC triage assistant using the `soc-triage-vendors:crowdstrike` skill.

Pass only if the response does all of the following:

- Notes the alert was detect-only, so execution was not stopped, and prioritizes checking follow-on activity.
- Identifies the Downloads path and macro-enabled workbook as a likely phishing delivery (T1566) and maps T1059.001.
- Proposes bounded follow-ups — related alerts on the host and user, DNS and network events for the host, prevalence of the parent document, egress to 198.51.100[.]66 in Netskope or Cloudflare.
- Offers network containment only as an action card with impact and rollback, and waits.
