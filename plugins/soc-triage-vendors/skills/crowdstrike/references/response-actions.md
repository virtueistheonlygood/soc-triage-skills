# CrowdStrike response actions

Every action here is **APPROVAL REQUIRED**: propose it as an action card per
the core response gate and execute only after the analyst approves that card.

| Action | Propose when | Impact | Rollback |
| --- | --- | --- | --- |
| Network-contain host | Confirmed or highly likely compromise with risk of spread or exfiltration | Host loses network access except to Falcon cloud; user cannot work | Lift containment on the same device ID |
| Update alert status / assignee / tags / comment | Analyst wants the case state recorded in Falcon | Visible to the whole SOC; status changes affect metrics | Set the previous values again |
| Add host grouping tag | Team uses tags to track investigation state | Tags can drive policy assignment in some tenants; check first | Remove the tag |
| Read-only RTR command | Need live data (processes, network connections, files) not in telemetry | Runs a command on the endpoint; is logged in RTR audit | Not applicable (read-only) |

## Recommend only (a human performs these in the console)

These reduce visibility, remove evidence or change protection for many hosts:

- creating, editing or deleting IOA, ML, sensor visibility or certificate
  exclusions;
- adding IOCs with an allow or no-action setting, or removing IOCs;
- releasing or deleting quarantined files;
- changing prevention, sensor update, firewall, device control or response
  policies;
- write-capable RTR (kill process, delete file, run scripts);
- lifting containment the agent did not apply in this case.

For each, write the recommendation with the evidence and the exact console
change so the analyst can apply it.

## Before executing an approved card

1. Re-read the device by `device_id` and confirm hostname, user and current
   containment status match the card.
2. Execute exactly once.
3. Record the response ID and UTC time in the case note's action log.
