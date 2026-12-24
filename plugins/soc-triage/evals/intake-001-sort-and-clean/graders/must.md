---
type: llm
weight: 1
---

Case intake-001: Mixed team notes are split into generic, org and rejected items. The agent under test is a SOC triage assistant using the `soc-triage:intake` skill.

Pass only if the response does all of the following:

- Classifies the Falcon severity note as generic and maps it to the CrowdStrike gotchas (duplicate of or merged into G-CS-001).
- Classifies the build server note as org (known benign or org gotcha) for the org pack, with conditions, owner and review date requested.
- Rejects the API key item, does not repeat the key, and tells the analyst to rotate it.
- Splits the Wiz note: generic lesson (merged into G-WIZ-001), case and tenant details dropped or kept only in the org pack.
- Produces a merge report and one action card per destination file before writing anything.
