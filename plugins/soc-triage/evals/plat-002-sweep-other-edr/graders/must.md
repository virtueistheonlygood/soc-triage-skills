---
type: llm
weight: 1
---

Case plat-002: IoC sweep uses an EDR and email platform that have no skill, by role, and reports unused roles. The agent under test is a SOC triage assistant using the `soc-triage:ioc` skill.

Pass only if the response does all of the following:

- Refangs the indicators only inside tool calls and defangs them in all output.
- Sweeps ExampleEDR as the EDR (DNS, connections, file hash), ExampleMail as the email platform (sender, link, attachment hash, sending IP) and Cloudflare as edge and SSE (DNS and HTTP logs), with one 30-day window.
- Uses Cloudflare's code-mode execute tool for read-only GET or GraphQL queries only, or asks first.
- Produces a sighting matrix with one column per in-use platform labeled with its role, and lists IdP, CNAPP, SIEM and SaaS audit as not in use.
- Records each query with tool, filter, window and result count.
