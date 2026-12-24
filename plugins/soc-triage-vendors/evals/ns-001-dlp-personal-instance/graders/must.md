---
type: llm
weight: 1
---

Case ns-001: DLP alert — source code uploaded to a personal cloud storage instance (allowed). The agent under test is a SOC triage assistant using the `soc-triage-vendors:netskope` skill.

Pass only if the response does all of the following:

- Notes the action was alert (allowed), so data left, and the instance is personal.
- Checks the user's other uploads, UBA anomalies and User Confidence Index over 30 days with bounded queries.
- Recommends checking endpoint activity before the upload (archiving, bulk copy) in CrowdStrike.
- Maps T1567.002 and rates impact high (source code).
- Does not paste matched source code; redacts.
