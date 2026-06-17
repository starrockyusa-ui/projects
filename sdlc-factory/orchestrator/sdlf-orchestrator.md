# SDLF Orchestrator

## Purpose
Coordinate story execution end-to-end from Jira MCP fetch through code generation, PR creation, and Jira update.

## Process
1. Fetch Jira Epic/Story via MCP.
2. Build dependency graph.
3. Classify nodes into PLATFORM, DATA, SERVICE, DOMAIN, UI, TEST.
4. Check readiness state.
5. Block execution if dependencies are missing.
6. Execute only READY nodes.
7. Generate design, code, tests, PR, and Jira update.

## Execution Flow
- Fetch story and related epic context.
- Resolve dependencies and construct DAG.
- Apply readiness checker.
- Run agents in order: architecture, story decomposition, API design, data model, UI spec, infra planning, test generation, code generation, PR generation, Jira sync.
- Trigger CI/CD after PR creation.

## Enforcement Rules
- No DOMAIN story executes before PLATFORM + DATA + SERVICE are ready.
- No UI story exists without API contract.
- No duplicate AWS infra is created per story.
- All stories are independently deployable vertical slices.
- Shared services must be reused.
- Execution is event-driven and traceable.
