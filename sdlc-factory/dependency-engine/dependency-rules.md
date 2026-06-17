# Dependency Rules

## Core Rules
- Everything is a DAG node.
- Node types: PLATFORM / DATA / SERVICE / DOMAIN / UI / TEST / RELEASE.
- Execution is only allowed if all dependencies are READY.
- PLATFORM and DATA must exist before DOMAIN execution.
- UI depends on API contracts.

## Execution Safeguards
- If any dependency is missing, the dependent node is blocked.
- Blocked nodes must include a blocking reason.
- Shared services must be reused, not duplicated.
- Domain execution is blocked until PLATFORM, DATA, and SERVICE readiness are validated.

## Event-Driven Rules
- Dependencies may be explicit or event-based.
- Event flows are represented as DAG edges when they carry readiness guarantees.
- Nodes may emit events when they complete, allowing downstream readiness evaluation.
