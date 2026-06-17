# ECS / Lambda Usage Rules

## Purpose
Define when to use ECS, Lambda, and serverless patterns in the SDLC factory.

## Rules
- Use Lambda for event-driven and short-lived processing.
- Use ECS/EKS for long-running services with container workloads.
- Prefer managed runtimes for AWS compute services.
- Keep service boundaries clear and independent.

## Guidance
- Use Lambda for ingestion, transformation, and event consumers.
- Use ECS for API backends and stateful services when needed.
- Avoid custom VM management unless required.
