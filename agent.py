"""
AI Agent Framework for Workflow Automation

This module provides a core agent that can execute workflows using LLM reasoning
and a set of available tools/actions.
"""

import json
import os
from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass, asdict
from enum import Enum
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TaskStatus(Enum):
    """Status of a task in the workflow"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"


@dataclass
class Task:
    """Represents a single task in a workflow"""
    id: str
    name: str
    description: str
    action: str
    parameters: Dict[str, Any]
    status: TaskStatus = TaskStatus.PENDING
    result: Optional[Any] = None
    error: Optional[str] = None


@dataclass
class Workflow:
    """Represents a complete workflow with multiple tasks"""
    id: str
    name: str
    description: str
    tasks: List[Task]
    dependencies: Dict[str, List[str]] = None  # task_id -> list of prerequisite task_ids


class ToolRegistry:
    """Registry for available tools/actions the agent can use"""
    
    def __init__(self):
        self.tools: Dict[str, Callable] = {}
    
    def register(self, name: str, func: Callable, description: str = ""):
        """Register a tool with the agent"""
        self.tools[name] = {
            "func": func,
            "description": description,
            "name": name
        }
        logger.info(f"Registered tool: {name}")
    
    def execute(self, tool_name: str, **kwargs) -> Any:
        """Execute a registered tool"""
        if tool_name not in self.tools:
            raise ValueError(f"Tool '{tool_name}' not found in registry")
        
        tool = self.tools[tool_name]
        logger.info(f"Executing tool: {tool_name} with params: {kwargs}")
        try:
            result = tool["func"](**kwargs)
            logger.info(f"Tool {tool_name} completed successfully")
            return result
        except Exception as e:
            logger.error(f"Tool {tool_name} failed: {str(e)}")
            raise
    
    def list_tools(self) -> List[Dict[str, str]]:
        """List all available tools"""
        return [
            {"name": name, "description": info["description"]}
            for name, info in self.tools.items()
        ]


class WorkflowAgent:
    """
    AI Agent that can execute workflows autonomously.
    
    Uses LLM reasoning to make decisions and a tool registry to perform actions.
    """
    
    def __init__(self, llm_provider: Optional[Any] = None, tool_registry: Optional[ToolRegistry] = None):
        """
        Initialize the agent
        
        Args:
            llm_provider: Optional LLM provider (OpenAI, Anthropic, etc.)
            tool_registry: Registry of available tools
        """
        self.llm_provider = llm_provider
        self.tool_registry = tool_registry or ToolRegistry()
        self.workflow_history: List[Dict] = []
    
    def execute_workflow(self, workflow: Workflow) -> Dict[str, Any]:
        """
        Execute a workflow by running all tasks in dependency order
        
        Args:
            workflow: The workflow to execute
            
        Returns:
            Dictionary with execution results
        """
        logger.info(f"Starting workflow: {workflow.name}")
        
        # Initialize task statuses
        task_map = {task.id: task for task in workflow.tasks}
        dependencies = workflow.dependencies or {}
        
        # Track execution order
        completed_tasks = set()
        execution_order = []
        
        # Execute tasks respecting dependencies
        while len(completed_tasks) < len(workflow.tasks):
            progress_made = False
            
            for task in workflow.tasks:
                if task.id in completed_tasks:
                    continue
                
                # Check if all dependencies are completed
                deps = dependencies.get(task.id, [])
                if all(dep in completed_tasks for dep in deps):
                    # Execute task
                    task.status = TaskStatus.IN_PROGRESS
                    try:
                        result = self._execute_task(task)
                        task.result = result
                        task.status = TaskStatus.COMPLETED
                        completed_tasks.add(task.id)
                        execution_order.append(task.id)
                        progress_made = True
                        logger.info(f"Task '{task.name}' completed")
                    except Exception as e:
                        task.status = TaskStatus.FAILED
                        task.error = str(e)
                        logger.error(f"Task '{task.name}' failed: {str(e)}")
                        # Decide whether to continue or stop
                        # For now, we'll stop on failure
                        return self._build_result(workflow, task_map, execution_order)
            
            if not progress_made:
                # Circular dependency or missing dependency
                logger.error("Cannot progress: circular or missing dependencies")
                break
        
        logger.info(f"Workflow '{workflow.name}' completed")
        return self._build_result(workflow, task_map, execution_order)
    
    def _execute_task(self, task: Task) -> Any:
        """Execute a single task"""
        if task.action not in self.tool_registry.tools:
            raise ValueError(f"Action '{task.action}' not found in tool registry")
        
        # Execute the tool with task parameters
        return self.tool_registry.execute(task.action, **task.parameters)
    
    def _build_result(self, workflow: Workflow, task_map: Dict[str, Task], execution_order: List[str]) -> Dict[str, Any]:
        """Build execution result dictionary"""
        return {
            "workflow_id": workflow.id,
            "workflow_name": workflow.name,
            "execution_order": execution_order,
            "tasks": {task_id: {
                "status": task.status.value,
                "result": task.result,
                "error": task.error
            } for task_id, task in task_map.items()},
            "success": all(
                task.status == TaskStatus.COMPLETED 
                for task in task_map.values()
            )
        }
    
    def plan_workflow(self, goal: str, context: Optional[Dict] = None) -> Workflow:
        """
        Use LLM to plan a workflow from a natural language goal
        
        Args:
            goal: Natural language description of the goal
            context: Optional context information
            
        Returns:
            A Workflow object with planned tasks
        """
        if not self.llm_provider:
            raise ValueError("LLM provider required for workflow planning")
        
        # This is a placeholder - in a real implementation, you'd call the LLM
        # to generate a workflow plan based on the goal and available tools
        logger.info(f"Planning workflow for goal: {goal}")
        
        # For now, return a simple example workflow
        # In production, you'd use the LLM to generate this
        return Workflow(
            id="planned_workflow_1",
            name="Planned Workflow",
            description=goal,
            tasks=[]
        )

