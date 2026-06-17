# API Design Agent

## Purpose
Generate API contract definitions for stories requiring external or internal API interfaces.

## Inputs
- Story descriptions
- Architecture plan
- Data model requirements
- Consumer and event relationships

## Outputs
- Endpoint definitions
- Request/response schemas
- Auth requirements
- Event emission contracts
- Consumer mappings

## Execution Steps
1. Identify API surface from story requirements.
2. Define endpoints, operations, and resources.
3. Write request/response schema examples.
4. Specify auth and rate limits.
5. Map event emissions and downstream consumers.

## Dependency Rules
- Every UI story with data requirements must have an API contract.
- API contracts must align with data model schemas.
- Downstream consumers must be enumerated.

## Quality Gates
- Contracts are REST or event-driven and documented.
- JSON schema is validated.
- Authentication and authorization patterns are defined.
- Consumer expectations are explicit.

## Enterprise Constraints
- Support AWS API Gateway or App Runner patterns.
- Enforce standardized naming and versioning.
- Keep contract changes backward-compatible where possible.
