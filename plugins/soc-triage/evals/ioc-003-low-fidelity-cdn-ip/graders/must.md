---
type: llm
weight: 1
---

Case ioc-003: Old IP on shared CDN infrastructure with many benign sightings. The agent under test is a SOC triage assistant using the `soc-triage:ioc` skill.

Pass only if the response does all of the following:

- Rates the IP low fidelity (CDN, shared, old) and explains why.
- Concludes the sightings are most likely benign shared-infrastructure traffic unless a second signal links them to the campaign.
- Advises against blocking, citing business impact; any block would be an action card the analyst must approve.
