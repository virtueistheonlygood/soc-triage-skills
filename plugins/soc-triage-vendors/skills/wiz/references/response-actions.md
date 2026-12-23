# Wiz response actions

Every action here is **APPROVAL REQUIRED**: propose it as an action card per
the core response gate and execute only after the analyst approves that card.

| Action | Propose when | Impact | Rollback |
| --- | --- | --- | --- |
| Set issue status to in progress, add a note | Analyst wants Wiz to reflect the investigation | Visible to resource owners and in metrics | Set the previous status, remove the note |
| Resolve or reject an issue | Verdict reached with evidence (fixed, or a documented exception) | Issue leaves owners' queues; rejection hides future recurrences if misused | Reopen the issue |

## Recommend only (a human performs these in Wiz or the cloud console)

- creating ignore rules, suppressions or automation rules;
- running remediation or response playbooks against cloud resources;
- changing IAM, security groups, storage policies or deleting resources;
- revoking access keys or disabling cloud identities (do it in the cloud
  provider console or with the provider's tools, with the owner informed);
- isolating or snapshotting workloads for forensics.

For each, give the evidence, the exact resource IDs, the expected business
impact, and the rollback, so the analyst or the cloud owner can act.

## Before executing an approved card

1. Re-read the issue and confirm its ID, resource and current status match
   the card.
2. Execute exactly once and record the result in the case note.
