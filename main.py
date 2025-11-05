"""
Main entry point for the AI Agent Workflow Automation system

Usage examples and CLI interface
"""

import argparse
import json
import sys
from pathlib import Path
from agent import WorkflowAgent, Workflow, Task, TaskStatus, ToolRegistry
from tools import register_default_tools
from workflow_loader import load_workflow_from_json, load_workflow_from_yaml


def create_example_workflow() -> Workflow:
    """Create a simple example workflow"""
    tasks = [
        Task(
            id="task1",
            name="Create greeting file",
            description="Create a file with a greeting message",
            action="write_file",
            parameters={
                "file_path": "greeting.txt",
                "content": "Hello, World! This file was created by the AI Agent."
            }
        ),
        Task(
            id="task2",
            name="Read greeting file",
            description="Read the greeting file we just created",
            action="read_file",
            parameters={
                "file_path": "greeting.txt"
            }
        ),
        Task(
            id="task3",
            name="Log completion",
            description="Log that the workflow completed",
            action="log_message",
            parameters={
                "message": "Example workflow completed successfully!",
                "level": "info"
            }
        )
    ]
    
    workflow = Workflow(
        id="example_1",
        name="Example Workflow",
        description="A simple example workflow demonstrating file operations",
        tasks=tasks,
        dependencies={
            "task2": ["task1"],
            "task3": ["task2"]
        }
    )
    
    return workflow


def main():
    parser = argparse.ArgumentParser(
        description="AI Agent for Workflow Automation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run example workflow
  python main.py --example

  # Load and run workflow from JSON file
  python main.py --workflow examples/data_processing_workflow.json

  # List available tools
  python main.py --list-tools
        """
    )
    
    parser.add_argument(
        "--example",
        action="store_true",
        help="Run an example workflow"
    )
    
    parser.add_argument(
        "--workflow",
        type=str,
        help="Path to workflow JSON or YAML file"
    )
    
    parser.add_argument(
        "--list-tools",
        action="store_true",
        help="List all available tools"
    )
    
    parser.add_argument(
        "--output",
        type=str,
        help="Output file for workflow results (JSON format)"
    )
    
    args = parser.parse_args()
    
    # Initialize agent and tools
    tool_registry = ToolRegistry()
    register_default_tools(tool_registry)
    agent = WorkflowAgent(tool_registry=tool_registry)
    
    # List tools if requested
    if args.list_tools:
        print("\nAvailable Tools:")
        print("=" * 60)
        for tool in tool_registry.list_tools():
            print(f"  {tool['name']:20s} - {tool['description']}")
        print()
        return
    
    # Determine which workflow to run
    workflow = None
    
    if args.example:
        workflow = create_example_workflow()
    elif args.workflow:
        workflow_path = Path(args.workflow)
        if not workflow_path.exists():
            print(f"Error: Workflow file not found: {args.workflow}")
            sys.exit(1)
        
        if workflow_path.suffix.lower() == '.json':
            workflow = load_workflow_from_json(str(workflow_path))
        elif workflow_path.suffix.lower() in ['.yaml', '.yml']:
            workflow = load_workflow_from_yaml(str(workflow_path))
        else:
            print(f"Error: Unsupported file format: {workflow_path.suffix}")
            sys.exit(1)
    else:
        parser.print_help()
        sys.exit(1)
    
    # Execute workflow
    print(f"\nExecuting workflow: {workflow.name}")
    print("=" * 60)
    
    result = agent.execute_workflow(workflow)
    
    # Print results
    print("\nWorkflow Execution Results:")
    print("=" * 60)
    print(json.dumps(result, indent=2, default=str))
    
    # Save results if output file specified
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2, default=str)
        print(f"\nResults saved to: {args.output}")
    
    # Exit with appropriate code
    sys.exit(0 if result["success"] else 1)


if __name__ == "__main__":
    main()

