# GitHub MCP Client

## Purpose
Define the GitHub MCP client interface for repository automation and PR creation.

## Methods
- `createBranch(branch_name, base_ref)`
- `createPR(title, body, head_branch, base_branch)`
- `getDependencies(pr_number)`
- `syncJira(issue_key, pr_url)`

## Contracts
- Must create branches and pull requests via GitHub API.
- Must support PR metadata retrieval.
- Must emit events for Jira sync.
- Must handle authorization securely.
