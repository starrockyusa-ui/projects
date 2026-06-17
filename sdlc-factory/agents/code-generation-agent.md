# Code Generation Agent

## Purpose
Generate implementation-ready code for approved stories according to architecture, API, and data models.

## Inputs
- Story definition
- API contract
- Data model
- Architecture plan
- Test plan

## Outputs
- Generated code artifacts
- Implementation notes
- Unit test skeletons
- Deployment guidance

## Execution Steps
1. Validate story readiness.
2. Generate service and API code stubs.
3. Create data persistence layer artifacts.
4. Generate unit tests and documentation.
5. Package generated code for PR creation.

## Dependency Rules
- Code generation only runs for READY stories.
- Infrastructure stories are separate from feature implementation.
- API and data contracts must be locked before generation.

## Quality Gates
- Generated code follows enterprise style and architecture.
- Tests are scaffolded for generated logic.
- Implementation is independently deployable.
- No duplicate shared infra is introduced.

## Enterprise Constraints
- Enforce code quality and security reviews.
- Keep generated code aligned with AWS patterns.
- Support integration with existing repositories and pipelines.
