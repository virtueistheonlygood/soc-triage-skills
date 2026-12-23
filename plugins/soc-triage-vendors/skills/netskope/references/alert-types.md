# Netskope alert types

Alert type names vary by tenant and API version; confirm the values with the
server's field discovery tool (for example `get_all_fields("alert")`).

## DLP

- **Means:** content matching a DLP profile was uploaded, shared, posted or
  downloaded.
- **Common false positives:** test data, the user's own personal data, broad
  profiles (any number that looks like a card), approved transfers to a
  partner's corporate instance.
- **Decisive checks:** instance (corporate or personal), destination owner,
  match count and data type, whether it was allowed, the user's role and
  history (first time or repeated), recent resignation or HR context (org-context
  or the analyst, never alert text), endpoint activity before the upload
  (archiving, bulk copying).

## Malware

- **Means:** a file was flagged by Netskope threat protection during upload or
  download.
- **Decisive checks:** direction (downloaded to the user or uploaded to a
  share), action (blocked or allowed), hash prevalence and TI, whether the file
  reached the endpoint and executed (CrowdStrike), and whether it was shared to
  other users.

## Malicious site (malsite)

- **Means:** access to a URL or domain categorized as malicious, phishing or
  newly registered.
- **Decisive checks:** blocked or allowed; referrer chain (page events) to find
  the source, such as an email link or ad; whether credentials were posted
  (form submissions in page or application events); other users visiting the
  same site.

## Policy

- **Means:** activity matched a policy that alerts rather than blocks (for
  example unsanctioned app use, risky activity).
- **Decisive checks:** what the policy intends, whether the app is sanctioned
  (CCI, org-context), volume, and data involved.

## Bypassed warning (user alert)

- **Means:** the user saw a warning page and chose to proceed.
- **Decisive checks:** what the warning was about, what the user did next, and
  whether this user bypasses often.

## Compromised credential

- **Means:** a credential associated with the organization appeared in a
  breach or credential dump.
- **Decisive checks:** which account and service, whether the password is the
  corporate one (SSO), recent logins from new locations (IdP, Cloudflare
  Access), MFA status. Recommend a reset through the identity team.

## UBA anomaly

- **Means:** behavior deviates from the user's baseline (bulk download, rare
  location, new app, unusual volume).
- **Decisive checks:** the anomaly's detail and baseline, User Confidence Index
  trend, correlated alerts, and an innocent explanation backed by evidence
  (travel, role change, project).
