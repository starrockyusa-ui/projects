# Test Generation Agent

## Purpose
Generate test plans and test artifacts for story execution.

## Inputs
- Story definitions
- API contracts
- Data schemas
- UI specs

## Outputs
- Unit test coverage plan
- Integration test scenarios
- Contract test matrix
- E2E and negative test cases

## Execution Steps
1. Identify test targets from story scope.
2. Map tests to API, data, UI, and domain flows.
3. Generate test cases and acceptance criteria.
4. Add error and edge-case coverage.
5. Create test execution readiness notes.

## Dependency Rules
- Tests require underlying story readiness.
- Contract tests depend on API schemas.
- E2E tests require end-to-end flow availability.

## Quality Gates
- Coverage is adequate for feature risk.
- Negative and boundary cases are included.
- Tests are mapped to stories and acceptance criteria.
- Test artifacts are traceable.

## Enterprise Constraints
- Support enterprise CI/CD test execution.
- Keep tests maintainable and automatable.
- Follow security and compliance test requirements.
