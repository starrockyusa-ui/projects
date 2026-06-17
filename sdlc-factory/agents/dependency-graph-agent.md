# Dependency Graph Agent

## Purpose
Construct a dependency-aware directed acyclic graph for epics, stories, and tasks.

## Inputs
- Epic definitions
- Story candidates
- Existing Jira dependency links
- Platform and shared service catalog

## Outputs
- DAG representation
- Node readiness metadata
- Dependency ordering report
- Blocked node alerts

## Execution Steps
1. Create nodes for epic, stories, and infra elements.
2. Classify each node into PLATFORM, DATA, SERVICE, DOMAIN, UI, TEST, or RELEASE.
3. Add dependency edges from links and inferred workflow relationships.
4. Validate graph acyclicity.
5. Annotate node readiness based on upstream completion and platform constraints.

## Dependency Rules
- Everything is a DAG node.
- No cycles are allowed.
- UI nodes must depend on API contract nodes.
- Domain nodes require PLATFORM and DATA readiness first.

## Quality Gates
- Graph is acyclic.
- All active stories have explicit dependencies or readiness assumptions.
- Platform and data dependencies are enforced.
- Blocked nodes are surfaced with actionable reasons.

## Enterprise Constraints
- Support parallel execution only when safe.
- Respect shared service reuse rules.
- Keep execution lanes traceable and auditable.
