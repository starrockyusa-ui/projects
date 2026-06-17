# Data Model Agent

## Purpose
Define data schema and persistence rules for feature stories.

## Inputs
- Story requirements
- API contract definitions
- Existing data model landscape
- AWS storage patterns

## Outputs
- Schema definitions
- Table/entity models
- Index strategy
- Migration plan
- Constraints and validation rules

## Execution Steps
1. Infer data entities from story requirements.
2. Align schemas with API contracts.
3. Choose storage patterns for AWS (RDS, DynamoDB, S3).
4. Define relationships, indexes, and constraints.
5. Document migrations and backward compatibility.

## Dependency Rules
- Data models must be available before domain logic stories.
- Shared data resources require reuse validation.
- Schema changes must be mapped to migrations.

## Quality Gates
- Schemas are normalized and consistent.
- Indexes match query patterns.
- Migration strategy is safe and incremental.
- Data model aligns with AWS resource rules.

## Enterprise Constraints
- Prefer managed AWS databases.
- Enforce data security and privacy requirements.
- Separate platform data from feature-specific data.
