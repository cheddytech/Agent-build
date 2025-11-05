"""
Workflow loader for loading workflows from JSON/YAML files
"""

import json
import yaml
from typing import Dict, Any
from agent import Workflow, Task, TaskStatus


def load_workflow_from_dict(data: Dict[str, Any]) -> Workflow:
    """Load a workflow from a dictionary"""
    tasks = []
    for task_data in data.get("tasks", []):
        task = Task(
            id=task_data["id"],
            name=task_data["name"],
            description=task_data.get("description", ""),
            action=task_data["action"],
            parameters=task_data.get("parameters", {}),
            status=TaskStatus.PENDING
        )
        tasks.append(task)
    
    workflow = Workflow(
        id=data["id"],
        name=data["name"],
        description=data.get("description", ""),
        tasks=tasks,
        dependencies=data.get("dependencies", {})
    )
    
    return workflow


def load_workflow_from_json(file_path: str) -> Workflow:
    """Load a workflow from a JSON file"""
    with open(file_path, 'r') as f:
        data = json.load(f)
    return load_workflow_from_dict(data)


def load_workflow_from_yaml(file_path: str) -> Workflow:
    """Load a workflow from a YAML file"""
    with open(file_path, 'r') as f:
        data = yaml.safe_load(f)
    return load_workflow_from_dict(data)

