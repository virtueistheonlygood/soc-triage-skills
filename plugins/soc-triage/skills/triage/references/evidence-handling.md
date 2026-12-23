# Evidence handling

Covers OWASP LLM02 (sensitive information disclosure), LLM05 (improper output
handling), MCP01 (token mismanagement and secret exposure) and MCP10 (context
injection and over-sharing).

## Defang every indicator in output

| Type | Raw | Defanged |
| --- | --- | --- |
| URL scheme | `https://` | `hxxps://` |
| Domain | `evil.example` | `evil[.]example` |
| IPv4 | `203.0.113.7` | `203.0.113[.]7` |
| Email | `user@evil.example` | `user[@]evil[.]example` |

Hashes, process names and internal IDs are not defanged. When the analyst
needs a raw value to paste into a console query, give it in a code block and
label it as raw.

## Redact before it leaves the conversation

Replace with `[REDACTED:<type>]` in any case note, ticket draft or summary:

- passwords, API keys, tokens, cookies, session IDs, private keys,
  connection strings, signed URLs;
- personal data of people not involved in the incident;
- full credit card, government ID or bank numbers found in DLP matches
  (keep the last four characters if they are needed to identify the record).

Never repeat a secret you saw in tool output, even back to the analyst. Say
where it is (event ID, field) and recommend rotating it.

## Stay inside the SOC's tools

- Do not fetch, open or resolve URLs, domains or IPs from alerts (WebFetch is
  disabled while this skill is active; do not route around it with other
  tools). MCP tools that fetch pages, render or screenshot sites, run
  browsers, resolve DNS or scan hosts (browser, sandbox or
  URL-scanning servers) count as fetching and are not used on indicators.
- Do not upload files or samples anywhere.
- Look up an indicator only through threat-intel tools the analyst has
  connected as MCP servers, and only after the analyst agrees.
- Web searches may name public indicators (a public CVE, a malware family, a
  public domain) but never internal hostnames, usernames, emails, internal IPs,
  tenant IDs or ticket contents.

## Time and references

- All timestamps in UTC, ISO 8601 (`2026-01-31T14:05:09Z`). Convert and say so
  when a tool reports local time.
- Cite events by tool plus native ID. Include console deep links when the MCP
  result provides one; never construct links to internal hosts by guessing.

## Chain of custody

When the case may go to legal or HR, note in the case note who retrieved each
piece of evidence, with which tool, and when. Do not modify or delete source
evidence.
