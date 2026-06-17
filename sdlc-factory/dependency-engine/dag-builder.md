# DAG Builder

## Purpose
Define the DAG construction process, node types, and dependency resolution rules.

## Rules
- Everything is represented as a DAG node.
- Node types include: PLATFORM, DATA, SERVICE, DOMAIN, UI, TEST, RELEASE.
- Graph edges represent explicit dependencies, blockers, or event flows.
- Nodes can only execute once upstream dependencies are READY.
- Cycles are prohibited.

## Concepts
- PLATFORM nodes represent shared infrastructure and platform services.
- DATA nodes represent schema, storage, and persistence readiness.
- SERVICE nodes represent backend services or integration points.
- DOMAIN nodes represent business functionality and feature logic.
- UI nodes represent screens and user interactions.
- TEST nodes represent validation and quality checks.
- RELEASE nodes represent release orchestration and deployment.

## Process
1. Collect epics, stories, and inferred tasks.
2. Build nodes with explicit type assignments.
3. Add dependency edges from Jira links and architecture inference.
4. Validate the graph is acyclic.
5. Annotate nodes with readiness and execution metadata.
