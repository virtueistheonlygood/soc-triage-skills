# Cloudflare response actions

Every action here is **APPROVAL REQUIRED** (core response gate). With the
recommended read-only permissions these are recommendations for a human; only
teams that have granted specific write permissions should execute them as
cards.

| Action | Propose when | Impact | Rollback |
| --- | --- | --- | --- |
| Block or challenge a source with a custom rule (IP, ASN, country, path) | Active attack not stopped by managed rules, high-confidence source | Legitimate users from that source are blocked or challenged; wide rules (ASN, country) have broad impact | Delete or disable the rule |
| Block a destination in Gateway | Malicious domain confirmed, users still reaching it | Users lose access to that destination | Remove the entry |
| Revoke a user's Access sessions | Suspected account takeover | User must re-authenticate to all Access apps | Not needed (user signs in again) |

## Recommend only (a human performs these)

- disabling, skipping or loosening any WAF, managed rule, rate limit or
  Gateway policy;
- adding anything to an allow or skip list;
- DNS record changes;
- account member, role and API token changes (revoking a suspicious token is
  urgent: escalate to the account owner);
- Logpush or logging configuration changes.

## Before executing an approved card

1. Re-read the target (zone, account, rule list) and confirm it matches the
   card.
2. Show the exact API call or code, execute once, record the result and
   response ID.
