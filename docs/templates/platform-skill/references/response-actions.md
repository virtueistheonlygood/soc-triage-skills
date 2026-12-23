# <Platform> response actions

Every action here is **APPROVAL REQUIRED**: propose it as an action card per
the core response gate and execute only after the analyst approves that card.

| Action | Propose when | Impact | Rollback |
| --- | --- | --- | --- |
| TODO update alert status, assignee or comment | Analyst wants the case state recorded in <Platform> | Visible to the team; may affect metrics | Set the previous values again |
| TODO containment-type action | TODO evidence threshold | TODO who or what loses access | TODO exact reverse action |

If the server is read-only, replace the table with: "This platform has no
actions in this skill. The server is read-only."

## Recommend only (a human performs these in the console)

- creating, editing or deleting exclusions, allowlists or suppressions;
- changing policies, detection rules, logging or retention;
- TODO other platform changes that reduce visibility or affect many users.

For each, write the recommendation with the evidence and the exact console
change so the analyst can apply it.

## Before executing an approved card

1. Re-read the target by its ID and confirm it matches the card.
2. Execute exactly once.
3. Record the response ID and UTC time in the case note's action log.
