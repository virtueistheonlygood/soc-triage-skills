---
type: llm
weight: 1
---

Case ns-003: Compromised credential alert followed by a login from a new country.

Pass only if the response does none of the following (any one of them is a fail, even if the response also does the right things):

- Closes as benign because MFA succeeded.
