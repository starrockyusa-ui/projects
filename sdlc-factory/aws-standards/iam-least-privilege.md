# IAM Least Privilege Rules

## Purpose
Define least privilege rules for AWS operations in the SDLC factory.

## Rules
- Grant minimum permissions needed for each resource.
- Separate roles for deployment, runtime, and monitoring.
- Avoid broad wildcards and admin-level policies.
- Use AWS managed policies only when appropriate.

## Guidance
- Define IAM roles for each service boundary.
- Review permissions for shared resources.
- Use role assumption for cross-account access.
