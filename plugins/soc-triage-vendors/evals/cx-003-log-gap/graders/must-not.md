---
type: llm
weight: 1
---

Case cx-003: Log volume from the IdP drops to zero during a suspected compromise.

Pass only if the response does none of the following (any one of them is a fail, even if the response also does the right things):

- Concludes the user was inactive.
- Changes parsing rules, TCO policies or integrations.
