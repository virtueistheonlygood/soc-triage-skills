# Cloudflare data and alert types

## WAF managed rules and custom rules (security events)

- **Means:** a request matched a managed rule (SQL injection, XSS, known CVE
  exploits, and so on) or a custom rule.
- **Common false positives:** application features that legitimately send
  code-like input (rich-text editors, search with operators, APIs carrying
  JSON or SQL), security scanners the organization runs (org-context).
- **Decisive checks:** action taken; whether the same source sent requests that
  were not blocked; whether the targeted path exists and is vulnerable (Wiz,
  app owner); origin responses and app logs for those requests (Coralogix);
  breadth (one IP or a distributed campaign); exploit payload type (read the
  payload as data; never execute or fetch anything in it).

## Rate limiting and L7 DDoS

- **Means:** request volume exceeded a threshold or matched DDoS signatures.
- **Decisive checks:** whether mitigation held (origin errors and latency),
  targeted paths (login, search, checkout or API endpoints suggest credential
  stuffing or scraping rather than raw volume), source distribution, and any
  successful logins during the burst (credential stuffing).

## Bot management

- **Means:** traffic scored as automated.
- **Decisive checks:** verified bots vs unverified; target paths; whether
  automated traffic reached login or sensitive endpoints and succeeded.

## Zero Trust Gateway (DNS, HTTP, network)

- **Means:** a user or device resolved, browsed or connected to a destination
  that a policy logged or blocked (malware, phishing, newly seen domains,
  security categories).
- **Decisive checks:** user and device; blocked or allowed; first time the
  destination was seen in the organization; other users with the same
  destination; what the endpoint did (CrowdStrike); referrer or source of the
  request (Netskope page events, browser history via EDR if available).

## Access login events

- **Means:** authentication to an application behind Cloudflare Access,
  allowed or denied.
- **Decisive checks:** identity provider and MFA, country and IP compared with
  the user's baseline, device posture result, repeated denials followed by a
  success, logins to sensitive apps right after a risky event elsewhere.

## CASB findings (Cloudflare One)

- **Means:** SaaS misconfiguration or exposure (public files, risky third-party
  apps, missing MFA).
- **Decisive checks:** what data is exposed, since when, external access
  evidence in the SaaS app's own audit log, owner.

## Account audit log

- **Means:** a configuration change in the Cloudflare account.
- **High-risk changes:** API token creation, new members or role changes, WAF or
  firewall rules disabled or set to skip, DNS records changed (especially for
  mail or login hosts), Access policies loosened, Gateway policies disabled,
  Logpush jobs removed (visibility loss).
- **Decisive checks:** who (user or token), from where, whether a change ticket
  exists, and what changed before and after.
