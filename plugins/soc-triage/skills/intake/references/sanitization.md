# Cleaning generic items for the public repository

Goal: keep the lesson, remove everything that identifies the organization,
its people or its environment.

## Replace or remove

| Found | Replace with |
| --- | --- |
| Org name, product codenames, team names | "the organization", "the platform team" |
| Internal domains and hostnames | `example.com`, `corp.example`, `host-example-01` |
| Public IPs | documentation ranges `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` |
| Internal IP ranges | "an internal range" (no real ranges) |
| Emails, usernames, account IDs | `user@example.com`, `jdoe-example`, `acc-example-01` |
| Tenant, account, subscription, project or org IDs | `<tenant-id>` placeholders |
| Real alert, case or ticket IDs and links | `SOC-1234`, `<alert-id>` |
| Real detection rule names unique to the org | a descriptive generic name |
| Dates tied to an incident | the date the entry is added |
| Vendor support case content | the public lesson only |

## Keep

- vendor names, product features and public field names;
- MITRE ATT&CK technique IDs;
- the check that resolves the pitfall and its effect on the verdict.

## Before proposing the write

1. Read the cleaned text once more as an outsider: could it identify the
   organization, a customer, a person or an incident? If yes, it is org.
2. The analyst runs the repository linter. Teams keep a private denylist of
   internal domains, hostnames, product names and people outside the
   repository and pass it to the linter (see `CONTRIBUTING.md`).
3. Note the source as a role ("SOC analyst", "vendor documentation"), never a
   person's name, in the public entry.
