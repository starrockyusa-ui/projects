# Execution Ordering

## Purpose
Define how the DAG is scheduled to preserve dependency safety and allow parallel execution when appropriate.

## Ordering Principles
- Use topological sort to derive an execution order.
- Prioritize PLATFORM, DATA, SERVICE before DOMAIN, UI, and TEST.
- Allow parallel execution only for nodes with no unresolved dependencies.
- Release nodes are executed last and require all dependent work to be complete.

## Execution Lanes
- PLATFORM: infrastructure and shared services
- DATA: schemas, storage, persistence
- SERVICE: APIs and backend services
- DOMAIN: business logic and vertical feature work
- UI: user interface and screen delivery
- TEST: validation, automation, contract tests
- RELEASE: deployment and production release orchestration

## Scheduling
1. Build in-degree counts from dependency edges.
2. Select all READY nodes with zero unresolved dependencies.
3. Execute nodes in priority order within the ready set.
4. Re-evaluate readiness as nodes complete.
5. Continue until all actionable nodes are scheduled.
