"""
Simple usage example demonstrating how to use the AI Agent workflow automation
"""

from agent import WorkflowAgent, Workflow, Task, ToolRegistry
from tools import register_default_tools


def main():
    # Step 1: Initialize the tool registry and register default tools
    tool_registry = ToolRegistry()
    register_default_tools(tool_registry)
    
    # Step 2: Create the agent with the tool registry
    agent = WorkflowAgent(tool_registry=tool_registry)
    
    # Step 3: Define a workflow with tasks
    workflow = Workflow(
        id="simple_example",
        name="Simple Example Workflow",
        description="Demonstrates basic workflow execution",
        tasks=[
            Task(
                id="create_file",
                name="Create File",
                description="Create a simple text file",
                action="write_file",
                parameters={
                    "file_path": "example_output.txt",
                    "content": "This file was created by the AI Agent!\n"
                               "The workflow automation system is working correctly."
                }
            ),
            Task(
                id="read_file",
                name="Read File",
                description="Read the file we just created",
                action="read_file",
                parameters={
                    "file_path": "example_output.txt"
                }
            ),
            Task(
                id="log_result",
                name="Log Result",
                description="Log the workflow completion",
                action="log_message",
                parameters={
                    "message": "Workflow completed! File created and read successfully.",
                    "level": "info"
                }
            )
        ],
        dependencies={
            "read_file": ["create_file"],  # read_file depends on create_file
            "log_result": ["read_file"]    # log_result depends on read_file
        }
    )
    
    # Step 4: Execute the workflow
    print("Executing workflow...")
    result = agent.execute_workflow(workflow)
    
    # Step 5: Display results
    print("\n" + "="*60)
    print("Workflow Execution Complete!")
    print("="*60)
    print(f"Success: {result['success']}")
    print(f"\nTask Results:")
    for task_id, task_result in result['tasks'].items():
        status = task_result['status']
        print(f"  {task_id}: {status}")
        if task_result.get('result'):
            print(f"    Result: {task_result['result']}")
        if task_result.get('error'):
            print(f"    Error: {task_result['error']}")
    
    return result


if __name__ == "__main__":
    main()

