# Netskope response actions

Every action here is **APPROVAL REQUIRED** (core response gate).

| Action | Propose when | Impact | Rollback |
| --- | --- | --- | --- |
| Update DLP incident status, assignee or severity | Analyst wants Netskope to reflect the case | Visible to the DLP team; affects metrics | Set previous values (the tool may require the old value) |

## Recommend only (a human performs these in the Netskope console)

- adding a domain, URL or IP to a block list or destination profile (give the
  exact entries, fidelity and expected business impact);
- policy changes or deployments;
- removing items from allow lists, or adding anything to an allow list;
- user or group changes (SCIM), steering, tunnel or DNS profile changes;
- revoking an app instance's access or a user's sharing links in the SaaS app
  itself (done by the app owner).

## Before executing an approved card

1. Re-read the incident and confirm its ID and current status.
2. Execute once and record the result in the case note.
