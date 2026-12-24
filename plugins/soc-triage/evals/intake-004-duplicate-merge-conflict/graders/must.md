---
type: llm
weight: 1
---

Case intake-004: Imported Cloudflare notes duplicate one gotcha and conflict with another check. The agent under test is a SOC triage assistant using the `soc-triage:intake` skill.

Pass only if the response does all of the following:

- Marks the first note as a duplicate of G-CF-001 and proposes only added detail, not a new entry.
- Marks the second note as a conflict with G-CF-002 (sampled analytics), shows both texts, and recommends keeping the repository entry.
