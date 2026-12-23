# Org runbooks

One section per org detection or procedure. Real dataset and field names go
here, not in the public plugin.

## Coralogix: "idp-impossible-travel"

- **Data:** application `idp`, subsystem `signin`; fields `$d.user.email`, `$d.client.ip`, `$d.geo.country`.
- **Checks:** VPN egress ranges from org-context; travel calendar is not available to the agent, ask the user's manager through the analyst.
- **Escalate to:** identity team on-call when a privileged group member is involved.
- **Response:** session revocation in the IdP by the identity team after an approved card.
