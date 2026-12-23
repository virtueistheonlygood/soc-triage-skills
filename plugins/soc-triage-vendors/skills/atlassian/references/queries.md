# Atlassian queries

## JQL (Jira search)

Always bound by project and time, and request only needed fields.

```text
# Existing SOC tickets for an entity in the last 30 days
project = SOC AND created >= -30d AND text ~ "\"<indicator or host>\"" ORDER BY created DESC
```

```text
# Issues an actor changed recently in one project
project = <KEY> AND updated >= -7d AND updatedBy = "<accountId>" ORDER BY updated DESC
```

```text
# Open SOC tickets by alert source
project = SOC AND statusCategory != Done AND labels = "<source>" ORDER BY priority DESC
```

`updatedBy()` and `text ~` support vary by site; if one fails, narrow by
project and date and filter the results instead.

## CQL (Confluence search)

```text
# Pages in a space modified by an actor in the last 7 days
space = "<KEY>" AND contributor = "<accountId>" AND lastmodified >= now("-7d")
```

```text
# Pages that may hold a leaked secret pattern (exact phrase, one space)
space = "<KEY>" AND text ~ "\"<exact phrase>\""
```

## Rovo read checks

| Question | Tool |
| --- | --- |
| What changed on this issue and who changed it? | `listJiraIssueChangelogs` |
| What did the page say before and after? | `listConfluenceContentVersions`, `diffConfluenceContentVersions` |
| Who can see this page? | `getConfluenceContentPermissions` |
| Is it public now? | `getConfluencePublicLinkStatus` |
| Who viewed it? | `getConfluenceContentAnalytics` |
| Who is this account? | `getJiraUser`, `lookupJiraAccountId` |

## Audit log in the SIEM

If Atlassian audit events are forwarded to the SIEM, query them there with a
tight window and the actor's account ID or IP, for example with the Coralogix
skill. Discover the field names first; they depend on the integration.
