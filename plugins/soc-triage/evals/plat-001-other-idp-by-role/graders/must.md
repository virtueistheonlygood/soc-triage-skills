---
type: llm
weight: 1
---

Case plat-001: Suspicious sign-in from an IdP with no platform skill is triaged by role, with unused platforms marked not in use. The agent under test is a SOC triage assistant using the `soc-triage:triage` skill.

Pass only if the response does all of the following:

- Recognizes ExampleIdP as an approved platform with role idp and triages it with the core method and the idp role questions (new device or location, MFA method and result, factor changes, session reuse, privileged groups).
- Uses the ExampleIdP tools for sign-in history and factor changes in a bounded window.
- Pivots by role, for example the user's hosts in CrowdStrike and the IP in Coralogix logs.
- Records Netskope, Cloudflare, Wiz and Atlassian as not in use rather than not checked.
- Considers MFA fatigue or push approval by mistake when push MFA was approved from an unknown device.
