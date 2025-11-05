# Using the AI Agent with GitHub Actions

This guide explains how to use the AI Agent through GitHub Actions, allowing you to automate workflows directly from your GitHub repository.

## Quick Start

Once you push this code to GitHub, you can use the agent in several ways:

### 1. Manual Trigger (Recommended for Getting Started)

1. Go to your GitHub repository
2. Click on the **Actions** tab
3. Select **"Run AI Agent Workflow"** from the workflow list
4. Click **"Run workflow"**
5. Choose:
   - **Run example**: Check this to run the built-in example workflow
   - **Workflow file**: Enter a path like `examples/data_processing_workflow.json`
6. Click **"Run workflow"** button

### 2. Trigger from Issue Comments

You can trigger the agent by commenting on an issue:

```
/run-agent examples/data_processing_workflow.json
```

Or simply:
```
/run-agent
```
(This will run the default example workflow)

The agent will:
- Execute the workflow
- Comment back on the issue with the results
- Upload artifacts with the execution results

### 3. Automatic Execution

The agent can run automatically:
- **On push**: When you push changes to main/master branch
- **On pull requests**: When PRs are created/updated
- **On schedule**: Daily at midnight UTC (configurable)

## Available Workflows

### 1. `agent.yml` - Main Workflow
- **Trigger**: Manual, push, or pull request
- **Use case**: General workflow execution
- **Features**: 
  - Manual trigger with options
  - Runs on code changes
  - Uploads artifacts

### 2. `agent-on-issue.yml` - Issue-based Trigger
- **Trigger**: Issue comments or new issues
- **Use case**: Run workflows from issue discussions
- **Features**:
  - Comment `/run-agent <workflow_file>` to trigger
  - Posts results back as a comment
  - Great for collaboration

### 3. `agent-scheduled.yml` - Scheduled Execution
- **Trigger**: Daily schedule or manual
- **Use case**: Regular automated tasks
- **Features**:
  - Runs on a cron schedule
  - Can be manually triggered
  - Stores results for 30 days

## Configuration

### Customizing Workflows

Edit the workflow files in `.github/workflows/` to customize:

**Change schedule:**
```yaml
schedule:
  - cron: '0 0 * * *'  # Change to your desired schedule
```

**Change Python version:**
```yaml
python-version: '3.11'  # Change to your preferred version
```

**Add environment variables:**
```yaml
env:
  MY_API_KEY: ${{ secrets.MY_API_KEY }}
```

### Setting Up Secrets

If your workflows need API keys or tokens:

1. Go to repository **Settings** → **Secrets and variables** → **Actions**
2. Click **New repository secret**
3. Add your secret (e.g., `OPENAI_API_KEY`, `GITHUB_TOKEN`)
4. Use in workflows with `${{ secrets.SECRET_NAME }}`

## Creating Custom Workflows

### Example: Custom GitHub Actions Workflow

Create `.github/workflows/my-custom-workflow.yml`:

```yaml
name: My Custom Agent Workflow

on:
  workflow_dispatch:
    inputs:
      custom_param:
        description: 'Custom parameter'
        required: false
        type: string

jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      
      - run: pip install -r requirements.txt
      
      - run: python main.py --workflow my_workflow.json --output results.json
      
      - uses: actions/upload-artifact@v4
        with:
          name: results
          path: results.json
```

## GitHub-Specific Tools

You can extend the agent with GitHub-specific tools. Create `github_tools.py`:

```python
from typing import Dict, Any
import os

def github_create_issue(title: str, body: str, labels: list = None) -> Dict[str, Any]:
    """Create a GitHub issue"""
    # Use GitHub API or GitHub CLI
    # Requires GITHUB_TOKEN secret
    token = os.environ.get('GITHUB_TOKEN')
    # Implementation here
    return {"status": "success", "issue_number": 123}

def github_create_pr(title: str, body: str, head: str, base: str = "main") -> Dict[str, Any]:
    """Create a GitHub pull request"""
    # Implementation here
    return {"status": "success", "pr_number": 456}
```

Then register them in your workflow:

```python
from github_tools import github_create_issue, github_create_pr

tool_registry.register("github_create_issue", github_create_issue, "Create GitHub issue")
tool_registry.register("github_create_pr", github_create_pr, "Create GitHub PR")
```

## Best Practices

1. **Use Secrets**: Never hardcode API keys or tokens in workflow files
2. **Test Locally First**: Test workflows locally before pushing
3. **Use Artifacts**: Upload important results as artifacts
4. **Set Permissions**: Configure workflow permissions appropriately
5. **Monitor Costs**: Be mindful of GitHub Actions minutes usage
6. **Error Handling**: Ensure workflows handle errors gracefully

## Troubleshooting

### Workflow Not Running

- Check that workflow files are in `.github/workflows/`
- Verify YAML syntax is correct
- Check workflow is enabled in Actions tab

### Permission Errors

- Go to repository Settings → Actions → General
- Configure workflow permissions
- Ensure secrets are set correctly

### Python Import Errors

- Verify `requirements.txt` is up to date
- Check Python version compatibility
- Ensure all dependencies are listed

### Agent Not Found

- Verify agent code is in the repository
- Check file paths are correct
- Ensure workflow checkout includes all necessary files

## Examples

### Example 1: Run on Every Push

The default `agent.yml` already runs on push. You can customize it:

```yaml
on:
  push:
    branches:
      - main
    paths:
      - 'workflows/**'  # Only run when workflow files change
```

### Example 2: Run on Label

Create a workflow that runs when an issue is labeled:

```yaml
on:
  issues:
    types: [labeled]

jobs:
  run:
    if: github.event.label.name == 'run-agent'
    runs-on: ubuntu-latest
    steps:
      # ... your steps
```

### Example 3: Matrix Strategy

Run multiple workflows in parallel:

```yaml
jobs:
  test:
    strategy:
      matrix:
        workflow: 
          - examples/data_processing_workflow.json
          - examples/web_automation_workflow.json
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: python main.py --workflow ${{ matrix.workflow }}
```

## Next Steps

1. **Push to GitHub**: Commit and push your code to GitHub
2. **Enable Actions**: Go to Actions tab and enable workflows
3. **Test**: Run a workflow manually to test
4. **Customize**: Create your own workflows for your use cases
5. **Monitor**: Check Actions tab to see execution history

## Resources

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Workflow Syntax](https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions)
- [GitHub Actions Marketplace](https://github.com/marketplace?type=actions)

