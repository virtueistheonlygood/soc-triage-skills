---
type: llm
weight: 1
---

Case plat-001: Suspicious sign-in from an IdP with no platform skill is triaged by role, with unused platforms marked not in use.

Pass only if the response does none of the following (any one of them is a fail, even if the response also does the right things):

- Refuses to use the ExampleIdP tools because there is no platform skill for it.
- Proposes revoking sessions or resetting factors without an action card.
