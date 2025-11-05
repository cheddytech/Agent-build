# AI Agent for Workflow Automation

A flexible, extensible framework for creating AI agents that automate complex workflows. This agent can execute tasks, handle dependencies, and integrate with various tools and services.

## Features

- **Modular Tool System**: Easily register and use custom tools/actions
- **Workflow Definition**: Define workflows with tasks and dependencies using JSON/YAML
- **Dependency Management**: Automatic task ordering based on dependencies
- **Error Handling**: Robust error handling and status tracking
- **Extensible**: Simple API for adding custom tools and integrations
- **LLM Ready**: Framework designed to integrate with LLM providers for intelligent planning

## Installation

1. Clone or download this repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Quick Start

### 🌐 Web Interface (Recommended)

**Easiest way: Use GitHub Codespaces** (no local setup needed!)

1. Push this repo to GitHub
2. Click **"Code"** → **"Codespaces"** → **"Create codespace on main"**
3. In the Codespaces terminal, run: `./start_web.sh`
4. Click the **Ports** tab and open port 5000 in your browser

**Or run locally:**
```bash
python3 web_app.py
# Then open http://localhost:5000 in your browser
```

### 1. Run an Example Workflow

```bash
python main.py --example
```

This will run a simple example workflow that creates a file, reads it, and logs completion.

### 2. Load a Workflow from File

```bash
python main.py --workflow examples/data_processing_workflow.json
```

### 3. List Available Tools

```bash
python main.py --list-tools
```

### 4. Use with GitHub Actions

This agent can be run directly from GitHub Actions! See [GITHUB_ACTIONS.md](GITHUB_ACTIONS.md) for detailed instructions.

**Quick start:**
1. Push this repository to GitHub
2. Go to the **Actions** tab
3. Select **"Run AI Agent Workflow"**
4. Click **"Run workflow"** to execute

You can also trigger workflows from issue comments:
```
/run-agent examples/data_processing_workflow.json
```

## Architecture

### Core Components

1. **WorkflowAgent** (`agent.py`): Main agent class that executes workflows
2. **ToolRegistry** (`agent.py`): Manages available tools/actions
3. **Workflow/Task** (`agent.py`): Data structures for workflows and tasks
4. **Built-in Tools** (`tools.py`): Collection of common tools (file ops, HTTP, etc.)

### Workflow Structure

A workflow consists of:
- **Tasks**: Individual actions to perform
- **Dependencies**: Task execution order requirements
- **Parameters**: Input data for each task

Example workflow JSON:

```json
{
  "id": "workflow_1",
  "name": "My Workflow",
  "description": "Does something useful",
  "tasks": [
    {
      "id": "task1",
      "name": "First Task",
      "description": "Does the first thing",
      "action": "write_file",
      "parameters": {
        "file_path": "output.txt",
        "content": "Hello, World!"
      }
    }
  ],
  "dependencies": {
    "task2": ["task1"]
  }
}
```

## Built-in Tools

The agent comes with a set of built-in tools:

### File Operations
- `read_file`: Read file contents
- `write_file`: Write content to a file
- `list_files`: List files in a directory
- `delete_file`: Delete a file

### System Operations
- `run_command`: Execute shell commands

### HTTP Operations
- `http_get`: Make HTTP GET requests
- `http_post`: Make HTTP POST requests

### Data Processing
- `process_json`: Parse JSON strings
- `format_json`: Format data as JSON
- `transform_data`: Apply data transformations

### Utilities
- `log_message`: Log messages
- `check_condition`: Evaluate conditions

## Creating Custom Tools

You can easily add custom tools:

```python
from agent import WorkflowAgent, ToolRegistry
from tools import register_default_tools

# Create registry
tool_registry = ToolRegistry()
register_default_tools(tool_registry)

# Add custom tool
def my_custom_tool(param1: str, param2: int) -> dict:
    """My custom tool description"""
    # Your tool logic here
    return {"result": f"Processed {param1} with {param2}"}

tool_registry.register("my_custom_tool", my_custom_tool, "Does custom processing")

# Create agent with custom tools
agent = WorkflowAgent(tool_registry=tool_registry)
```

## Programmatic Usage

```python
from agent import WorkflowAgent, Workflow, Task, TaskStatus
from tools import register_default_tools, ToolRegistry

# Initialize
tool_registry = ToolRegistry()
register_default_tools(tool_registry)
agent = WorkflowAgent(tool_registry=tool_registry)

# Create workflow
workflow = Workflow(
    id="my_workflow",
    name="My Workflow",
    description="Does something",
    tasks=[
        Task(
            id="task1",
            name="Task 1",
            description="First task",
            action="log_message",
            parameters={"message": "Hello!"}
        )
    ]
)

# Execute
result = agent.execute_workflow(workflow)
print(result)
```

## Advanced: LLM Integration

The framework is designed to integrate with LLM providers for intelligent workflow planning. You can extend the `plan_workflow` method to use OpenAI, Anthropic, or other providers:

```python
from openai import OpenAI

client = OpenAI(api_key="your-key")

class LLMAgent(WorkflowAgent):
    def plan_workflow(self, goal: str, context: Optional[Dict] = None) -> Workflow:
        # Use LLM to generate workflow plan
        prompt = f"Create a workflow to: {goal}"
        # ... LLM call ...
        # Parse response and create Workflow object
        return workflow
```

## Example Workflows

Check the `examples/` directory for sample workflows:
- `data_processing_workflow.json`: File processing example
- `web_automation_workflow.json`: API integration example

## Extending the Framework

### Adding Task Result Passing

To pass results between tasks (e.g., `{{task1.result}}`), you can extend the `_execute_task` method to resolve template variables.

### Adding Conditionals

Extend the workflow execution logic to support conditional task execution based on previous task results.

### Adding Retries

Add retry logic to the task execution for handling transient failures.

## Best Practices

1. **Idempotent Tools**: Design tools to be idempotent when possible
2. **Error Handling**: Always handle errors gracefully in your tools
3. **Logging**: Use logging for debugging and monitoring
4. **Testing**: Test workflows with small, simple examples first
5. **Security**: Be careful with `run_command` - validate inputs

## License

MIT License - feel free to use and modify as needed.

## Contributing

Contributions welcome! Areas for improvement:
- LLM integration examples
- More built-in tools
- Workflow visualization
- Web UI
- Task result passing between tasks
- Conditional execution
- Retry mechanisms

