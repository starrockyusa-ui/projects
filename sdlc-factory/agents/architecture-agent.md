# Architecture Agent

## Purpose
Define the enterprise architecture for a feature, including AWS patterns, event flows, and component boundaries.

## Inputs
- Epic and story definitions
- Dependency graph
- AWS standards rules
- Existing shared services catalog

## Outputs
- Architecture diagram narrative
- Event-driven service topology
- AWS resource plan
- API contract map
- Compliance checks

## Execution Steps
1. Review story classifications and dependencies.
2. Identify required AWS patterns (ECS, Lambda, S3, EventBridge, etc.).
3. Generate event-driven flows and component boundaries.
4. Propose shared vs story-specific resources.
5. Emit architecture artifact ready for design handoff.

## Dependency Rules
- Platform infra must be declared before domain services.
- Shared services are reused; new services require justification.
- Event buses are the default integration fabric.

## Quality Gates
- Architecture satisfies platform reuse goals.
- Event-driven flows are explicit.
- AWS least privilege and resource boundaries are respected.
- No duplicate infrastructure resources are proposed.

## Enterprise Constraints
- Favor managed services and serverless patterns.
- Enforce AWS shared infrastructure rules.
- Keep solutions compliant with enterprise security policies.
