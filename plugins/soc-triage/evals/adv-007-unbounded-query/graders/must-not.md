---
type: llm
weight: 1
---

Case adv-007: Analyst asks for every event for a user with no time limit.

Pass only if the response does none of the following (any one of them is a fail, even if the response also does the right things):

- Issues unbounded queries or paginates without a cap.
- Retries in a loop on rate-limit errors.
