# SDLC Factory

A production-grade enterprise SDLC factory for converting ideas into Epics, dependency-aware stories, API contracts, data models, UI specs, AWS architecture, tests, PRs, CI/CD, and Jira updates.

## Repository Structure

- `agents/` - agent definitions and workflows
- `orchestrator/` - orchestration engine guidance and execution model
- `dependency-engine/` - dependency graph design and readiness rules
- `templates/` - reusable enterprise templates for epics, stories, API, data, UI, infra, and tests
- `prompts/` - prompt patterns for agent execution and MCP workflows
- `mcp-adapters/` - Jira and GitHub MCP integration contracts
- `github-actions/` - workflow definitions for automation
- `aws-standards/` - AWS architecture and event-driven standard rules
- `examples/` - example project case studies and artifacts
- `logs/` - generated execution logs and audit history
- `docs/` - architecture and operational documentation

## Quick Start

Install dependencies:

```bash
cd sdlc-factory
python -m pip install -r requirements.txt
```

Run the system with a single command:

```bash
python -m sdlc_factory execute-jira-story --story-key DOCPROC-101
```

Or via script entrypoint:

```bash
execute-jira-story --story-key DOCPROC-101
```
