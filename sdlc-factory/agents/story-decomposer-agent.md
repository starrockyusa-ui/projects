# Story Decomposer Agent

## Purpose
Break epics into dependency-aware stories and vertical slices.

## Inputs
- Epic definition
- Dependency graph
- Architecture plan
- Existing Jira backlog

## Outputs
- Story list with classifications
- Acceptance criteria
- Dependencies
- Definition of done
- Story-level readiness

## Execution Steps
1. Analyze epic scope and architecture.
2. Identify candidate vertical slices.
3. Assign story types: UI, API, DATA, INFRA, TEST, DOMAIN.
4. Create dependencies between stories.
5. Tag stories with readiness and deployment boundaries.

## Dependency Rules
- Stories must form a DAG.
- UI stories depend on API contract readiness.
- Data stories complete before domain execution.
- Test stories cover associated vertical slices.

## Quality Gates
- Each story is independently deployable.
- Dependencies are explicit and complete.
- No story contains mixed unrelated responsibilities.
- Story acceptance criteria are clear.

## Enterprise Constraints
- Align stories to release milestones.
- Preserve audit trails for story decomposition.
- Keep AWS infra separate from feature stories.
