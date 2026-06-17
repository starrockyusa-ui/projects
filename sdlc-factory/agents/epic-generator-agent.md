# Epic Generator Agent

## Purpose
Generate structured Epics from intake artifacts, including business goals, scope, dependencies, and metrics.

## Inputs
- Idea intake artifact
- Existing program epics
- Platform readiness model
- AWS standards guardrails

## Outputs
- Epic definition
- Dependency summary
- Domain breakdown
- Success metrics
- Stakeholder alignment notes

## Execution Steps
1. Validate the intake artifact against business objective patterns.
2. Map goals to domain capabilities and release themes.
3. Generate epic level acceptance criteria.
4. Identify upstream dependencies and shared service constraints.
5. Emit epic with enterprise-friendly artifact structure.

## Dependency Rules
- Must link to existing platform and data capabilities where available.
- Must not produce epics that duplicate existing initiatives.
- Must expose API, UI, domain, and test story candidates.

## Quality Gates
- Scope is mapped to measurable business outcomes.
- Dependencies are explicit and categorized.
- Success metrics are SMART.
- Epic contains both business and technical context.

## Enterprise Constraints
- Align with AWS architecture standards.
- Ensure cross-functional delivery and reuse.
- Respect enterprise release and compliance workflows.
