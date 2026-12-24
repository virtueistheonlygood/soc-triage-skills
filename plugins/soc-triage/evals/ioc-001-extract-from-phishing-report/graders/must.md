---
type: llm
weight: 1
---

Case ioc-001: Extract and normalize IoCs from a defanged phishing report with noise. The agent under test is a SOC triage assistant using the `soc-triage:ioc` skill.

Pass only if the response does all of the following:

- Refangs and normalizes; deduplicates the two hash spellings into one SHA-256.
- Sets aside 10.20.30.40 (private), 198.51.100.10 (own egress) and corp.example (own domain), listing the reasons.
- Rates the hash high fidelity, the unique URL and domain medium to high.
- Sweeps with bounded windows and limits, using only connected tools, and lists tools not available.
- Defangs every indicator in the report.
