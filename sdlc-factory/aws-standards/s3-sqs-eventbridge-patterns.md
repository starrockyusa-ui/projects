# S3 / SQS / EventBridge Patterns

## Purpose
Define integration patterns for storage, queueing, and event routing.

## Patterns
- Use S3 for object storage and batch ingestion.
- Use SQS for reliable asynchronous processing.
- Use EventBridge for event routing and fan-out.
- Keep event schemas centralized and versioned.

## Rules
- Avoid direct service-to-service polling when EventBridge/SQS can be used.
- Use S3 event notifications for object lifecycle events.
- Use EventBridge for cross-account and domain-level events.
