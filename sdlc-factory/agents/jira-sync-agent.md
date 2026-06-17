# Jira Sync Agent

## Purpose
Synchronize story status, comments, and dependencies between SDLC factory and Jira.

## Inputs
- Story execution status
- PR metadata
- Dependency graph state
- Jira issue metadata

## Outputs
- Jira comments
- Status transitions
- Dependency updates
- Execution audit logs

## Execution Steps
1. Fetch Jira story and epic state.
2. Compare current status to execution state.
3. Add comments and update statuses.
4. Sync dependency links or blockers.
5. Emit audit trail for Jira updates.

## Dependency Rules
- Only update Jira when a story execution state changes.
- Do not override manual Jira transitions without approval.
- Blocked nodes must be represented as Jira blockers.

## Quality Gates
- Jira updates are idempotent.
- Comments contain execution reasons and PR links.
- Status transitions match enterprise workflows.
- Audit logs are generated.

## Enterprise Constraints
- Respect Jira workflow permissions.
- Keep data privacy in comments.
- Support MCP integration patterns.
