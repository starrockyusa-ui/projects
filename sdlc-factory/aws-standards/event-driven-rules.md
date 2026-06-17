# Event-Driven Architecture Rules

## Purpose
Define event-driven integration patterns for enterprise SDLC solutions.

## Rules
- Prefer EventBridge or SNS for service-to-service events.
- Use SQS for reliable queueing between services.
- Avoid synchronous coupling between UI and backend services.
- Represent event flows as dependency edges in the DAG.

## Patterns
- Event producers emit domain events.
- Event consumers subscribe to the event bus.
- Shared event schemas are centrally managed.
- Event-driven execution is traceable and auditable.
