# Wiz issue and threat types

## TOXIC_COMBINATION

- **Means:** several risk factors on one resource combine into an attack path,
  for example internet exposure plus a critical exploitable vulnerability plus
  a high-privilege identity or access to sensitive data.
- **Common false positives:** exposure that is actually fronted by a WAF or
  allowlist Wiz cannot see, a vulnerability that is not reachable in the
  running configuration, a non-production resource with synthetic data.
  Each needs evidence, not assumption.
- **Decisive checks:** is the exposure real (public IP or endpoint, port open
  to 0.0.0.0/0, auth required or not)? Is the vulnerability exploitable
  remotely and known exploited? What does the attached identity allow? What
  data is reachable? Any threats or detections on the resource?

## CLOUD_CONFIGURATION

- **Means:** a resource violates a configuration rule (public storage,
  disabled logging, missing encryption, overly permissive IAM, open security
  group).
- **Common false positives:** intentionally public assets (static website
  buckets), documented exceptions, short-lived build resources.
- **Decisive checks:** what data is in or behind it; who can access it; since
  when; whether access logs show external reads (Coralogix or cloud audit
  logs); whether the rule's exception process covers it (org-context).

## VULNERABILITY

- **Means:** a workload, image or host has a known vulnerability.
- **Decisive checks:** exploitability (network reachable, exploit public or
  known exploited), exposure of the workload, privileges of the workload
  identity, fix availability, and whether the vulnerable package is actually
  loaded. Escalate when an internet-exposed asset has a known-exploited
  vulnerability and there are signs of attempts.

## THREAT_DETECTION (threats and detections)

Runtime sensor detections and cloud-event detections. Treat as possible
active incidents.

### Suspicious cloud API activity

- **Examples:** console or API use from an unusual location or ASN, access key
  used from outside the expected environment, enumeration bursts, disabling of
  logging or guardrails, creation of access keys or new admin identities.
- **Decisive checks:** which identity (human, role, service account, access
  key), its normal behavior, source IP and user agent (as data), what changed,
  and whether the same key or IP touched other accounts. Check the IdP and
  Cloudflare Access for the human behind it.

### Runtime workload threats

- **Examples:** reverse shell, crypto-mining process, unexpected binary
  execution in a container, access to the cloud metadata service from an
  unusual process, container escape indicators.
- **Decisive checks:** process tree and image, whether the binary is part of
  the image, network destinations, whether metadata credentials were used
  afterwards from elsewhere (T1552.005), and other pods or hosts from the same
  image.

### Data access threats

- **Examples:** unusual bulk reads from storage, access to secrets managers,
  snapshot sharing to external accounts.
- **Decisive checks:** volume and destination, identity, whether the external
  account belongs to the organization (org-context), and whether data left
  (Netskope, Cloudflare Gateway for egress from users; cloud logs for the rest).
