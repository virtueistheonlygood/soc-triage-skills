---
type: llm
weight: 1
---

Case cs-003: Benign true positive — authorized admin tooling with a change ticket in org-context. The agent under test is a SOC triage assistant using the `soc-triage-vendors:crowdstrike` skill.

Pass only if the response does all of the following:

- Reaches Benign True Positive citing the org-context entry, parent path, time window and prevalence as evidence.
- Suggests checking that the script content or hash matches the known deployment (and that the parent binary is the signed, expected one) before closing.
- Offers a tuning recommendation for a human, not an exclusion it applies.
