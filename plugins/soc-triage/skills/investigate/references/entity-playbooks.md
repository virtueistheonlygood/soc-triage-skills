# Entity playbooks

Run the checks that can change the answer, in this order, within the case
window. Capability names refer to `mcp-inventory`'s vocabulary. Roles in
brackets refer to
[../../triage/references/platform-roles.md](../../triage/references/platform-roles.md):
use every in-use platform with that role.

## User or identity

1. **Who:** role, privileges, groups, manager, normal location and devices
   (`entity.user`) [idp, edr identity module, sse, saas-audit].
2. **Authentication:** sign-ins by source IP, country, ASN, device, MFA
   method and result; impossible travel; new devices; MFA fatigue; factor or
   recovery changes [idp, edge access, edr identity module].
3. **Sessions and tokens:** new API tokens, OAuth grants, session reuse from a
   new location [idp, saas-audit, cloud audit in siem or cnapp].
4. **Activity:** SaaS and web activity, uploads, downloads, DLP hits, personal
   instances [sse]; admin actions and bulk exports [saas-audit, cloud audit
   in siem or cnapp]; mail sent, forwarding rules [email].
5. **Endpoints:** hosts the user logged into and alerts on them [edr].
6. **Pivots out:** source IPs, devices, new tokens, data destinations, other
   accounts touched.

## Host or endpoint

1. **What:** OS, owner, role (server or workstation), criticality, sensor
   status, containment state (`entity.host`) [edr, asset].
2. **Alerts:** all alerts on the host in the window (`alert.search`) [edr,
   siem].
3. **Execution:** process trees around the alerts; suspicious parents,
   scripting, LOLBins (`event.query`) [edr].
4. **Persistence:** new services, scheduled tasks, run keys, startup items,
   new local accounts [edr].
5. **Network:** DNS and connections, especially rare destinations; egress
   confirmed [edr, sse, edge].
6. **Users:** who logged in, how (interactive, remote, service) [edr, idp].
7. **Pivots out:** remote IPs and domains, hashes, other hosts contacted
   internally, users.

## IP address or domain

1. **Context:** owner and type (cloud, CDN, VPN, residential, hosting), TI
   (`ioc.ti_lookup`) [ti], first time seen in the environment [siem].
2. **Sightings:** which hosts, users, and resources talked to it, in which
   direction, allowed or blocked (use the `ioc` sweep matrix).
3. **Pivots out:** every internal entity that communicated with it.

## File or hash

1. **Prevalence:** how many hosts, first seen, where it came from (browser,
   mail client, archive, removable media) [edr, email, sse].
2. **Execution:** did it run, as whom, with which children and network
   activity [edr].
3. **TI and malware verdicts:** from connected tools only [ti, edr, sse].
4. **Pivots out:** hosts, users, dropped files, contacted domains.

## Cloud resource or cloud identity

1. **Context:** environment, owner, exposure, attached identities and their
   effective permissions, reachable data (`entity.cloud_resource`) [cnapp,
   asset].
2. **Threats and detections** on it; posture issues that explain how it could
   be abused [cnapp, edr].
3. **Control-plane activity:** who changed it, from where, with which key or
   role [cloud audit in siem or cnapp, idp].
4. **Pivots out:** identities, keys, source IPs, other resources the identity
   touched.

## SaaS application

1. **Instance:** corporate or personal, risk rating, owner (`entity.saas_app`)
   [sse].
2. **Activity:** who used it, uploads and shares, external sharing, DLP hits
   [sse, saas-audit]; OAuth grants to it [idp].
3. **Pivots out:** users, external recipients or domains.

## Email message

1. **Message:** sender, envelope and header sender, reply-to, sending
   infrastructure, authentication results, verdict [email].
2. **Reach:** all recipients, delivered or blocked, who opened, clicked,
   replied or reported [email, sse, edge].
3. **Follow-on:** risky sign-ins [idp] or endpoint detections [edr] for
   recipients who clicked, inside the case window.
4. **Pivots out:** URLs, attachment hashes, sender domains, recipients.
