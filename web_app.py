"""
Web interface for the AI Agent Workflow Automation system

Run this with: python3 web_app.py
Then access at: http://localhost:5000
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
import json
import os
from pathlib import Path
from agent import WorkflowAgent, Workflow, Task, TaskStatus, ToolRegistry
from tools import register_default_tools
from workflow_loader import load_workflow_from_json, load_workflow_from_yaml
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Initialize agent
tool_registry = ToolRegistry()
register_default_tools(tool_registry)
agent = WorkflowAgent(tool_registry=tool_registry)


@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')


@app.route('/api/tools', methods=['GET'])
def list_tools():
    """Get list of available tools"""
    tools = tool_registry.list_tools()
    return jsonify({"tools": tools})


@app.route('/api/workflows', methods=['GET'])
def list_workflows():
    """List available workflow files"""
    workflows = []
    examples_dir = Path('examples')
    if examples_dir.exists():
        for file in examples_dir.glob('*.json'):
            workflows.append({
                "name": file.stem,
                "path": str(file)
            })
        for file in examples_dir.glob('*.yaml'):
            workflows.append({
                "name": file.stem,
                "path": str(file)
            })
        for file in examples_dir.glob('*.yml'):
            workflows.append({
                "name": file.stem,
                "path": str(file)
            })
    return jsonify({"workflows": workflows})


@app.route('/api/workflow/<path:file_path>', methods=['GET'])
def get_workflow(file_path):
    """Load a workflow file"""
    try:
        if file_path.endswith('.json'):
            workflow = load_workflow_from_json(file_path)
        elif file_path.endswith(('.yaml', '.yml')):
            workflow = load_workflow_from_yaml(file_path)
        else:
            return jsonify({"error": "Unsupported file format"}), 400
        
        # Convert to dict
        workflow_dict = {
            "id": workflow.id,
            "name": workflow.name,
            "description": workflow.description,
            "tasks": [
                {
                    "id": task.id,
                    "name": task.name,
                    "description": task.description,
                    "action": task.action,
                    "parameters": task.parameters
                }
                for task in workflow.tasks
            ],
            "dependencies": workflow.dependencies or {}
        }
        return jsonify(workflow_dict)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/execute', methods=['POST'])
def execute_workflow():
    """Execute a workflow"""
    try:
        data = request.json
        
        if data.get('workflow_file'):
            # Load from file
            file_path = data['workflow_file']
            if file_path.endswith('.json'):
                workflow = load_workflow_from_json(file_path)
            elif file_path.endswith(('.yaml', '.yml')):
                workflow = load_workflow_from_yaml(file_path)
            else:
                return jsonify({"error": "Unsupported file format"}), 400
        elif data.get('workflow'):
            # Create from JSON
            workflow_data = data['workflow']
            tasks = []
            for task_data in workflow_data.get('tasks', []):
                task = Task(
                    id=task_data['id'],
                    name=task_data['name'],
                    description=task_data.get('description', ''),
                    action=task_data['action'],
                    parameters=task_data.get('parameters', {}),
                    status=TaskStatus.PENDING
                )
                tasks.append(task)
            
            workflow = Workflow(
                id=workflow_data['id'],
                name=workflow_data['name'],
                description=workflow_data.get('description', ''),
                tasks=tasks,
                dependencies=workflow_data.get('dependencies', {})
            )
        else:
            return jsonify({"error": "No workflow provided"}), 400
        
        # Execute workflow
        result = agent.execute_workflow(workflow)
        return jsonify(result)
    
    except Exception as e:
        logger.error(f"Error executing workflow: {str(e)}")
        return jsonify({"error": str(e), "success": False}), 500


@app.route('/api/example', methods=['POST'])
def run_example():
    """Run the example workflow"""
    try:
        from main import create_example_workflow
        workflow = create_example_workflow()
        result = agent.execute_workflow(workflow)
        return jsonify(result)
    except Exception as e:
        logger.error(f"Error running example: {str(e)}")
        return jsonify({"error": str(e), "success": False}), 500


if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    
    print("\n" + "="*60)
    print("🤖 AI Agent Web Interface")
    print("="*60)
    print("\nStarting server...")
    print("Access the web interface at: http://localhost:5000")
    print("\nPress CTRL+C to stop the server")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)

