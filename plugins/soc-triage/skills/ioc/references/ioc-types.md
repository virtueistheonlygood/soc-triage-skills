# IoC types, normalization and fidelity

## Refang input

Analysts and reports defang indicators. Normalize before matching:
`hxxp` / `hxxps` to `http` / `https`, `[.]` `(.)` `{.}` `[dot]` to `.`,
`[@]` `[at]` to `@`, `[:]` to `:`, remove spaces inserted inside values.
Keep the original string for the report.

## Types

| Type | Recognize | Normalize | Watch out for |
| --- | --- | --- | --- |
| IPv4 | four octets 0-255 | strip leading zeros, drop port into its own field | private (10/8, 172.16/12, 192.168/16), CGNAT (100.64/10), loopback, link-local, documentation ranges, your NAT egress |
| IPv6 | hex groups with `:` | compress to canonical form | link-local `fe80::/10`, ULA `fc00::/7`, documentation `2001:db8::/32` |
| CIDR | IP plus prefix | keep as range | very wide ranges (prefix shorter than /24 for IPv4) are context, not indicators |
| Domain | labels with a public suffix | lowercase, strip trailing dot, convert punycode both ways | subdomains of shared services (cloud storage, CDNs, URL shorteners, dynamic DNS), parked or sinkholed domains, look-alike characters |
| URL | scheme plus host plus path | lowercase scheme and host only, keep path and query | tracking parameters, redirectors, per-victim tokens (the path may be unique while the host is shared) |
| MD5 / SHA-1 / SHA-256 | 32 / 40 / 64 hex characters | lowercase | hashes of empty files or common installers; MD5 collisions; prefer SHA-256 |
| Email address | local@domain | lowercase domain | spoofed display names, reply-to vs from vs return-path |
| User agent | free text | keep exact | trivially spoofed; low fidelity alone |
| File name / path | free text | keep exact | trivially changed; context only |
| Registry key, mutex, named pipe | Windows artifacts | keep exact | some are legitimate software defaults |
| CVE | `CVE-YYYY-NNNN+` | uppercase | context for exposure, not a sighting indicator |

## Fidelity (how much one sighting means)

Based on the pyramid of pain: the harder the indicator is for an attacker to
change, the more a match means.

| Fidelity | Typical IoCs | Use |
| --- | --- | --- |
| High | file hashes of non-common files, unique full URLs, attacker-registered domains with TI attribution, unique mutexes | a sighting justifies investigation; blocking is reasonable |
| Medium | domains without attribution, IPs of dedicated hosting with TI support, email sender addresses | corroborate with a second signal before acting |
| Low | IPs of CDNs, cloud providers, VPNs, Tor exits, shared hosting; user agents; file names; very old IoCs (IPs older than about 30 days, domains older than about 90 days without fresh TI) | context only; never block or decide on these alone |

Raise or lower fidelity when TI confidence or the age of the report says so,
and state the reason.

## Set aside by default (analyst can override)

- internal and reserved ranges, the organization's own domains and egress IPs
  (org-context);
- documentation and test values (`example.com`, `.example`, `.test`,
  `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`, `2001:db8::/32`);
- top-level infrastructure that would match everything (public DNS resolvers,
  major CDN anycast addresses, OS update domains).
