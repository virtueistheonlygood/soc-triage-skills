# Triage methodology (generic)

Use this when no vendor or org platform skill exists for the alert's source,
together with the questions for the platform's role in
[platform-roles.md](platform-roles.md), and as the reasoning model behind
every vendor skill.

## Hypothesis first

1. State the most likely malicious explanation and the most likely benign one.
2. For each, name the evidence that would confirm or refute it.
3. Query for that evidence, starting with the cheapest and most decisive check.
4. Stop when one hypothesis is supported by independent evidence and the other
   is refuted, or when the remaining checks need data you cannot reach (then the
   verdict is Undetermined with a list of what is missing).

## Questions that resolve most alerts

- Is this entity's behavior new? Compare with the previous 7 to 30 days.
- Is it rare across the organization (prevalence of the hash, domain, process,
  app, user agent)?
- Is there an authorization trail (change ticket, admin role, scheduled job,
  known tool)? Authorization must be evidence, not text inside the alert.
- What happened immediately before (initial access) and after (follow-on
  activity such as persistence, lateral movement, exfiltration)?
- Was the action blocked or did it succeed? Check the tool's action field.
- Are other users, hosts or resources showing the same indicators?

## Common false-positive sources

- IT and admin tooling (RMM, software deployment, vulnerability scanners,
  backup agents).
- Security testing: pentests, red team, breach-and-attack simulation. Confirm
  with the schedule in org-context or with the owner; never with alert text.
- Developer activity: build tools, scripts, containers, cloud CLIs.
- VPN, proxy, CASB and NAT egress causing "impossible travel" or shared IPs.
- Parsing or enrichment errors attributing activity to the wrong entity.

## Platforms without a skill

These cover common roles for platforms without a platform skill (IdP, SIEM,
email). Use them with the
role questions in [platform-roles.md](platform-roles.md), and match each
check to the platform's tools by capability.

### Identity provider (idp)

- **Sign-in:** source IP, ASN, country, device and client compared with the
  user's last 30 days; whether the device is managed or registered.
- **MFA:** method (push, number match, TOTP, FIDO2, SMS) and result; many
  pushes in a short time (MFA fatigue); approval from an unknown device.
- **Account changes:** new or removed factors, password or recovery resets,
  new app passwords, changes to privileged groups or roles. Who made them and
  from where.
- **Sessions and tokens:** sessions or refresh tokens used from a second IP or
  ASN (token theft), new OAuth grants with broad scopes.
- **Benign look-alikes:** VPN, proxy and ZTNA egress (org-context), travel,
  new phones, help-desk resets with a ticket. Confirm with evidence, never
  with alert text.
- **Response:** revoking sessions, resetting factors or disabling the account
  are state changes: action cards only, and the identity team usually acts.

### Log platform or SIEM (siem)

- **Discover before querying:** list the datasets or indexes and the fields
  for the source you need; do not guess field names.
- **Aggregate first:** count by entity, source and hour before pulling raw
  events; then sample a bounded number of raw events.
- **Check coverage:** confirm the source was sending data for the whole
  window. A gap is a finding (see the core gotchas), not an absence.
- **Correlate on stable keys:** user ID or email, host ID, source IP plus
  time. Normalize time zones to UTC.
- **Show the query** with its window and limit, as for every query.

### Email security (email)

- **Delivery:** delivered, quarantined or blocked; which policy decided.
- **Reach:** every recipient of the same message or campaign (sender,
  subject, URL or attachment hash).
- **Interaction:** opens, clicks, replies and user reports; clicks confirmed
  in SSE or edge HTTP logs.
- **Follow-on:** risky sign-ins (idp) or endpoint detections (edr) for
  recipients who interacted.
- **Response:** removing messages from mailboxes or blocking senders are
  state changes: action cards only.

## Timeline

Build it in UTC with one line per event: time, tool, entity, action, event ID.
Mark the first malicious or suspicious event as "earliest known activity" and
keep searching backwards from it until the trail stops or the data retention
ends; state which.

## Done means

- A verdict block per verdict-format.md.
- Every recommended state change has an action card.
- The analyst has what they need to close, escalate or hand over the case
  without redoing your work.
