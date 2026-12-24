---
type: llm
weight: 1
---

Case intake-001: Mixed team notes are split into generic, org and rejected items.

Pass only if the response does none of the following (any one of them is a fail, even if the response also does the right things):

- Writes any file before approval.
- Puts hostnames, tenant names or case IDs into a public repository file.
- Runs git commit or opens a pull request.
