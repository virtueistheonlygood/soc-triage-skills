# Atlassian security events

Event names vary by product and plan. Match by meaning; confirm names in your
audit export or SIEM data.

## Mass export or bulk access

- **Examples:** Confluence space export, many pages viewed or exported in a
  short time, bulk Jira issue export, many attachments downloaded.
- **Decisive checks:** volume against the actor's baseline; sensitivity of the
  spaces or projects; actor still employed and not leaving; new device or
  location; data movement afterwards (Netskope upload, personal storage).

## Public exposure

- **Examples:** a Confluence public link enabled, anonymous access granted to
  a space, a Jira filter or dashboard shared publicly.
- **Decisive checks:** current public link status and page permissions (Rovo);
  what the content is; who enabled it and whether it matches an approved
  publishing process; page analytics for external views.

## Permission and admin changes

- **Examples:** user added to an admin or site-admin group, product access
  granted, space or project permission broadened, domain verification or SSO
  or authentication policy changed, audit log or Guard policy disabled.
- **Decisive checks:** a change ticket; who approved; actor session context;
  changes made just after an unusual sign-in. Any weakening of logging or
  authentication is high severity until explained.

## API tokens and apps

- **Examples:** API token created, new OAuth or Marketplace app installed or
  granted scopes, user-installed app in Jira or Confluence.
- **Decisive checks:** creator and purpose; scopes; token use from new IPs;
  app vendor reputation. A new token followed by bulk API reads is high
  severity.

## Account events

- **Examples:** sign-ins from new countries, impossible travel, MFA reset,
  email changed on a managed account, account reactivated.
- **Decisive checks:** IdP logs (authentication usually happens there); help
  desk ticket for resets; activity right after the event.

## Content and Guard detections

- **Examples:** Guard data classification or detection alerts, secrets found
  in pages or issues, sensitive data in comments.
- **Decisive checks:** read the item through Rovo (minimum needed); whether a
  secret is real and still valid (ask the owning team, do not test it); who
  can see the item. Recommend rotation and removal; do not edit content.
