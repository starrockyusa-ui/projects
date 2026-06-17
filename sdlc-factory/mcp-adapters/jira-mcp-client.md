# Jira MCP Client

## Purpose
Define the Jira MCP client interface for fetching and updating Jira issues.

## Methods
- `getEpic(epic_key)`
- `getStory(story_key)`
- `getDependencies(issue_key)`
- `updateStatus(issue_key, status)`
- `syncJira(issue_key, payload)`

## Contracts
- Must support Jira issue and epic retrieval.
- Must retrieve issue links, comments, and fields.
- Must support status transitions via MCP.
- Must produce audit-friendly output.
