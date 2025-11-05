# GitHub Actions Workflows

This directory contains GitHub Actions workflows for running the AI Agent.

## Available Workflows

### `agent.yml`
Main workflow that can be triggered manually or automatically on push/PR events.

**Usage:**
- Go to Actions tab → Run AI Agent Workflow → Run workflow
- Or it will run automatically on push to main/master

### `agent-on-issue.yml`
Trigger workflows from issue comments.

**Usage:**
- Comment on an issue: `/run-agent <workflow_file>`
- The agent will execute and comment results back

### `agent-scheduled.yml`
Run workflows on a schedule (daily at midnight UTC by default).

**Usage:**
- Runs automatically on schedule
- Can also be triggered manually

## Documentation

See [GITHUB_ACTIONS.md](../GITHUB_ACTIONS.md) for complete documentation on using GitHub Actions with this agent.

