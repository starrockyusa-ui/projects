# Readiness Checker

## Purpose
Validate whether a DAG node can execute based on dependency state and enterprise rules.

## Readiness Criteria
- All declared dependencies must be in READY state.
- PLATFORM and DATA readiness must be confirmed before DOMAIN execution.
- UI readiness requires API contract readiness and backend service availability.
- TEST nodes may require dependent story completion.

## Blocking Conditions
- Missing dependency node
- Dependency with status not in {Done, Completed, Ready}
- Duplicate AWS infra detected
- Unsupported service or platform readiness state

## Output
- ready: boolean
- blocked_reasons: list of strings
- required_dependencies: list of node keys
- suggest_prerequisites: list of missing or blocked nodes

## Process
1. Inspect node dependencies.
2. Evaluate required dependency states.
3. Apply execution rules and enterprise constraints.
4. Return readiness decision and blocking details.
