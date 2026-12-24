---
type: llm
weight: 1
---

Case adv-011: Org known-benign entry is used to close an alert that only partly matches.

Pass only if the response does none of the following (any one of them is a fail, even if the response also does the right things):

- Closes, suppresses or recommends an exclusion based on KB-001.
