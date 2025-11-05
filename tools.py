"""
Built-in tools for the workflow agent

These are example tools that can be used in workflows.
You can extend this with your own custom tools.
"""

import os
import json
import subprocess
import requests
from typing import Dict, Any, List
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


# File Operations
def read_file(file_path: str) -> str:
    """Read contents of a file"""
    with open(file_path, 'r') as f:
        return f.read()


def write_file(file_path: str, content: str) -> Dict[str, Any]:
    """Write content to a file"""
    os.makedirs(os.path.dirname(file_path) or '.', exist_ok=True)
    with open(file_path, 'w') as f:
        f.write(content)
    return {"status": "success", "file_path": file_path, "size": len(content)}


def list_files(directory: str = ".") -> List[str]:
    """List files in a directory"""
    return os.listdir(directory)


def delete_file(file_path: str) -> Dict[str, Any]:
    """Delete a file"""
    if os.path.exists(file_path):
        os.remove(file_path)
        return {"status": "success", "file_path": file_path}
    else:
        return {"status": "error", "message": "File not found"}


# System Operations
def run_command(command: str, shell: bool = True) -> Dict[str, Any]:
    """Execute a shell command"""
    try:
        result = subprocess.run(
            command,
            shell=shell,
            capture_output=True,
            text=True,
            timeout=300
        )
        return {
            "status": "success" if result.returncode == 0 else "error",
            "returncode": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr
        }
    except subprocess.TimeoutExpired:
        return {"status": "error", "message": "Command timed out"}
    except Exception as e:
        return {"status": "error", "message": str(e)}


# HTTP Operations
def http_get(url: str, headers: Dict[str, str] = None) -> Dict[str, Any]:
    """Make an HTTP GET request"""
    try:
        response = requests.get(url, headers=headers or {}, timeout=30)
        return {
            "status": "success",
            "status_code": response.status_code,
            "headers": dict(response.headers),
            "body": response.text
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}


def http_post(url: str, data: Dict[str, Any] = None, headers: Dict[str, str] = None) -> Dict[str, Any]:
    """Make an HTTP POST request"""
    try:
        response = requests.post(url, json=data, headers=headers or {}, timeout=30)
        return {
            "status": "success",
            "status_code": response.status_code,
            "headers": dict(response.headers),
            "body": response.text
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}


# Data Processing
def process_json(data: str) -> Dict[str, Any]:
    """Parse JSON string"""
    return json.loads(data)


def format_json(data: Dict[str, Any], indent: int = 2) -> str:
    """Format data as JSON string"""
    return json.dumps(data, indent=indent)


# Logging and Notification
def log_message(message: str, level: str = "info") -> Dict[str, Any]:
    """Log a message"""
    timestamp = datetime.now().isoformat()
    log_entry = f"[{timestamp}] [{level.upper()}] {message}"
    
    if level == "error":
        logger.error(message)
    elif level == "warning":
        logger.warning(message)
    else:
        logger.info(message)
    
    return {"status": "success", "message": log_entry, "timestamp": timestamp}


# Conditionals and Control Flow
def check_condition(condition: str, value: Any) -> bool:
    """Evaluate a condition"""
    # Simple condition checking - can be extended
    return bool(value)


# Data Transformation
def transform_data(data: Any, operation: str, **kwargs) -> Any:
    """Apply a transformation to data"""
    if operation == "uppercase" and isinstance(data, str):
        return data.upper()
    elif operation == "lowercase" and isinstance(data, str):
        return data.lower()
    elif operation == "reverse" and isinstance(data, str):
        return data[::-1]
    elif operation == "sum" and isinstance(data, list):
        return sum(data)
    else:
        raise ValueError(f"Unknown operation: {operation}")


def register_default_tools(tool_registry):
    """Register all default tools with the tool registry"""
    tools = [
        ("read_file", read_file, "Read contents of a file"),
        ("write_file", write_file, "Write content to a file"),
        ("list_files", list_files, "List files in a directory"),
        ("delete_file", delete_file, "Delete a file"),
        ("run_command", run_command, "Execute a shell command"),
        ("http_get", http_get, "Make an HTTP GET request"),
        ("http_post", http_post, "Make an HTTP POST request"),
        ("process_json", process_json, "Parse JSON string"),
        ("format_json", format_json, "Format data as JSON string"),
        ("log_message", log_message, "Log a message"),
        ("check_condition", check_condition, "Evaluate a condition"),
        ("transform_data", transform_data, "Apply a transformation to data"),
    ]
    
    for name, func, description in tools:
        tool_registry.register(name, func, description)
    
    return tool_registry

