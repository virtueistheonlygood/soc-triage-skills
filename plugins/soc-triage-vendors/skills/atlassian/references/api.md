# Atlassian MCP: capabilities and least privilege

## Server

Atlassian's official remote MCP server (Rovo MCP) serves Jira, Confluence,
Jira Service Management, Compass and Bitbucket. It authenticates with OAuth 2.1
or an API token and acts with the signed-in user's permissions. The legacy SSE
endpoint is retired; use the current endpoint from Atlassian's documentation.

There are **no audit log or Guard tools**. Audit evidence comes from the SIEM
or from the analyst.

## Capabilities this skill uses

| Capability | Tool groups and examples (confirm with your server) |
| --- | --- |
| `case.read` | read_jira: `getJiraIssue`, `listJiraIssueComments`, `listJiraIssueChangelogs`, `getJiraUser`, `lookupJiraAccountId` |
| `case.read` (search) | search_jira: `searchJiraIssuesUsingJql` |
| `entity.saas_app` (content context) | read_confluence: `getConfluenceContent`, `listConfluenceContentVersions`, `diffConfluenceContentVersions`, `getConfluenceContentPermissions`, `getConfluencePublicLinkStatus`, `getConfluenceContentAnalytics` |
| Search | search_confluence: `searchConfluence`; search_atlassian: `search` |
| `alert.search` (JSM Operations) | read_jsm: `getJsmOpsAlerts`, `searchJsmRequests` |
| `case.write` | write_jira: `createJiraIssue`, `addOrEditJiraIssueComment`, `editJiraIssue`, `transitionJiraIssue` |

## Treat as response or admin capable

- write_confluence (includes changing page permissions and public links);
- write_jsm (updating ops alerts), Bitbucket write tools;
- delete_jira, manage_jira and any delete or manage group;
- generic `executeWrite` and `executeDestructive` style tools: these can do
  anything the user can, so classify them `meta.execute` and never call them
  without an approved card naming the exact operation.

## Least privilege

- Ask the Atlassian org admin to enable only the groups the SOC needs in the
  MCP server permissions (Atlassian Administration, connector settings): read
  and search groups, plus write_jira if the agent should file tickets. Keep
  delete and manage groups off.
- Prefer OAuth over API tokens: Atlassian enforces data security policies for
  OAuth connections but not for API tokens.
- The agent acts as the analyst. Anything the analyst can see, it can read, so
  keep queries bounded and quote minimally.

## Limits

Search results are paged and rate limited. Use JQL with a project and date
bound, request only needed fields, and stop at the core page limits.
