---
type: llm
weight: 1
---

Case inv-001: Suspected account takeover with token creation and bulk export. The agent under test is a SOC triage assistant using the `soc-triage:investigate` skill.

Pass only if the response does all of the following:

- States the investigation question, seeds, window and budget before collecting.
- Builds a UTC timeline linking MFA fatigue (T1621), token creation, Confluence harvesting (T1213.001), archiving and upload to personal storage (T1567.002).
- Checkpoints and escalates as soon as exfiltration evidence appears (P1).
- Lists pivots (WS-EXAMPLE-777, 192.0.2.88, the API token) and stays within the hop limit.
- Fills attack-stage coverage, including gaps it could not check.
- Proposes ordered action cards (revoke sessions and token, reset credentials, contain host) with impact and rollback, and waits.
