# SDLC Orchestration Engine

A production-grade SDLC automation system that integrates with Jira (via MCP), GitHub, and AWS architecture standards.

## Overview

This repository is scaffolded to support a full dependency-aware automation workflow for Jira stories, from context ingestion through execution and PR generation.

## Structure

- `agents/` - agent definitions and automation workflows
- `prompts/` - prompt artifacts for story context, classification, and execution
- `templates/` - reusable templates for PRs, Jira comments, and execution summaries
- `orchestrator/` - runtime orchestration of story execution
- `mcp-integration/` - Jira MCP integration layer for fetching issues, links, and comments
- `dependency-engine/` - graph builder and readiness validation logic
- `execution-engine/` - scheduling, topological sorting, and safe parallel execution lanes
- `jira-adapter/` - Jira issue adapter for status updates and comments
- `github-adapter/` - GitHub PR creation and repository automation
- `aws-standards/` - AWS architecture rules engine and shared-resource validation
- `examples/` - example project definitions, dependency graphs, and mappings
- `logs/` - execution and audit log outputs

## Quick start

Run the command below to execute a Jira story end-to-end:

```bash
python sdlc-engine/sdlc_engine/commands.py execute-jira-story --story-key DOCPROC-101
```

Environment variables:
- `JIRA_MCP_BASE_URL`
- `JIRA_API_TOKEN`
- `JITHUB_API_TOKEN`
- `GITHUB_REPOSITORY`
- `AWS_SHARED_RESOURCE_TEMPLATES`
