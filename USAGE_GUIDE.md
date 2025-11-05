# How to Use the AI Agent

This guide shows you all the different ways to use the AI Agent for workflow automation.

## Method 1: Command Line Interface (CLI)

The easiest way to get started is using the command-line interface.

### 1. List Available Tools

See what tools are available:

```bash
python main.py --list-tools
```

### 2. Run the Built-in Example

Run a simple example workflow:

```bash
python main.py --example
```

This will:
- Create a file called `greeting.txt`
- Read the file
- Log completion

### 3. Run a Workflow from a JSON File

```bash
python main.py --workflow examples/data_processing_workflow.json
```

### 4. Save Results to a File

```bash
python main.py --example --output results.json
```

## Method 2: Programmatic Usage (Python)

### Basic Example

Create a file `my_workflow.py`:

```python
from agent import WorkflowAgent, Workflow, Task
from tools import register_default_tools, ToolRegistry

# Initialize the agent
tool_registry = ToolRegistry()
register_default_tools(tool_registry)
agent = WorkflowAgent(tool_registry=tool_registry)

# Create a workflow
workflow = Workflow(
    id="my_workflow",
    name="My First Workflow",
    description="Does something useful",
    tasks=[
        Task(
            id="task1",
            name="Create File",
            description="Creates a file",
            action="write_file",
            parameters={
                "file_path": "my_file.txt",
                "content": "Hello from the agent!"
            }
        ),
        Task(
            id="task2",
            name="Log Message",
            description="Logs a message",
            action="log_message",
            parameters={
                "message": "Workflow completed!",
                "level": "info"
            }
        )
    ],
    dependencies={
        "task2": ["task1"]  # task2 runs after task1
    }
)

# Execute the workflow
result = agent.execute_workflow(workflow)
print(f"Success: {result['success']}")
```

Run it:
```bash
python my_workflow.py
```

### See the Simple Example

A complete example is already provided:

```bash
python examples/simple_usage.py
```

## Method 3: Create Workflows in JSON

Create a file `my_workflow.json`:

```json
{
  "id": "my_custom_workflow",
  "name": "My Custom Workflow",
  "description": "Does custom automation",
  "tasks": [
    {
      "id": "fetch_data",
      "name": "Fetch Data",
      "description": "Get data from API",
      "action": "http_get",
      "parameters": {
        "url": "https://api.github.com/users/octocat"
      }
    },
    {
      "id": "save_data",
      "name": "Save Data",
      "description": "Save the response",
      "action": "write_file",
      "parameters": {
        "file_path": "api_data.json",
        "content": "{{fetch_data.result.body}}"
      }
    }
  ],
  "dependencies": {
    "save_data": ["fetch_data"]
  }
}
```

Run it:
```bash
python main.py --workflow my_workflow.json
```

## Method 4: Add Custom Tools

Create a file `custom_agent.py`:

```python
from agent import WorkflowAgent, Workflow, Task
from tools import register_default_tools, ToolRegistry

# Create registry
tool_registry = ToolRegistry()
register_default_tools(tool_registry)

# Add your custom tool
def calculate_total(items: list) -> dict:
    """Calculate total from a list of numbers"""
    total = sum(items)
    return {"total": total, "count": len(items)}

tool_registry.register("calculate_total", calculate_total, "Calculate sum of numbers")

# Create agent with custom tools
agent = WorkflowAgent(tool_registry=tool_registry)

# Use your custom tool in a workflow
workflow = Workflow(
    id="calculation_workflow",
    name="Calculation Workflow",
    description="Uses custom calculation tool",
    tasks=[
        Task(
            id="calc",
            name="Calculate",
            description="Calculate total",
            action="calculate_total",
            parameters={
                "items": [10, 20, 30, 40]
            }
        )
    ]
)

result = agent.execute_workflow(workflow)
print(result)
```

## Common Use Cases

### 1. File Processing Pipeline

```python
workflow = Workflow(
    id="file_pipeline",
    name="File Processing Pipeline",
    description="Process multiple files",
    tasks=[
        Task(id="read", name="Read File", description="Read input", 
             action="read_file", parameters={"file_path": "input.txt"}),
        Task(id="transform", name="Transform", description="Transform data",
             action="transform_data", parameters={"data": "{{read.result}}", "operation": "uppercase"}),
        Task(id="write", name="Write Output", description="Save result",
             action="write_file", parameters={"file_path": "output.txt", "content": "{{transform.result}}"})
    ],
    dependencies={"transform": ["read"], "write": ["transform"]}
)
```

### 2. API Integration

```python
workflow = Workflow(
    id="api_workflow",
    name="API Integration",
    description="Fetch and process API data",
    tasks=[
        Task(id="fetch", name="Fetch API", description="Get data",
             action="http_get", parameters={"url": "https://api.example.com/data"}),
        Task(id="parse", name="Parse JSON", description="Parse response",
             action="process_json", parameters={"data": "{{fetch.result.body}}"})
    ],
    dependencies={"parse": ["fetch"]}
)
```

### 3. System Automation

```python
workflow = Workflow(
    id="system_automation",
    name="System Automation",
    description="Run system commands",
    tasks=[
        Task(id="list_files", name="List Files", description="List directory",
             action="run_command", parameters={"command": "ls -la"}),
        Task(id="log_result", name="Log", description="Log completion",
             action="log_message", parameters={"message": "Directory listed", "level": "info"})
    ],
    dependencies={"log_result": ["list_files"]}
)
```

## Available Built-in Tools

### File Operations
- `read_file(file_path)` - Read file contents
- `write_file(file_path, content)` - Write to file
- `list_files(directory)` - List directory contents
- `delete_file(file_path)` - Delete a file

### System Operations
- `run_command(command, shell=True)` - Execute shell command

### HTTP Operations
- `http_get(url, headers=None)` - GET request
- `http_post(url, data=None, headers=None)` - POST request

### Data Processing
- `process_json(data)` - Parse JSON
- `format_json(data, indent=2)` - Format as JSON
- `transform_data(data, operation, **kwargs)` - Transform data (uppercase, lowercase, reverse, sum)

### Utilities
- `log_message(message, level="info")` - Log message
- `check_condition(condition, value)` - Check condition

## Tips

1. **Start Simple**: Begin with one or two tasks, then add complexity
2. **Use Dependencies**: Always define task dependencies to ensure correct execution order
3. **Error Handling**: Check the `result['success']` field and handle errors appropriately
4. **Test Tools**: Test individual tools before using them in complex workflows
5. **Logging**: Use `log_message` to track workflow progress

## Next Steps

- Check out the example workflows in the `examples/` directory
- Read the full README.md for architecture details
- Create your own workflows for your specific use cases
- Extend with LLM integration for intelligent planning

