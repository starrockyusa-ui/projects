# PR Generation Agent

## Purpose
Generate PR artifacts and branch metadata for story delivery.

## Inputs
- Story implementation plan
- Generated code artifacts
- Jira story context
- Dependency graph

## Outputs
- PR title and description
- Branch name recommendations
- Review checklist
- Jira link updates

## Execution Steps
1. Build branch and PR naming conventions.
2. Generate PR summary and dependency notes.
3. Include test and deployment validation items.
4. Prepare Jira update content.
5. Emit PR payload for GitHub.

## Dependency Rules
- PRs must reference story dependencies and readiness.
- Code generation must be complete before PR generation.
- Jira story context must be attached.

## Quality Gates
- PR description is complete and auditable.
- Branch naming follows enterprise rules.
- Review checklist covers code, tests, and infra.
- Jira story and PR are linked.

## Enterprise Constraints
- Enforce mandatory PR reviews.
- Support automated CI validation.
- Keep PR artifacts traceable to stories and epics.
