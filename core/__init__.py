"""
AEGIS Core Module
Multi-agent orchestration framework core components.
"""

from .orchestrator import Orchestrator
from .config import Config, load_config
from .task import Task, TaskResult, TaskStatus
from .agent import BaseAgent, AgentType

__version__ = "0.1.0"
__all__ = [
    "Orchestrator",
    "Config",
    "load_config",
    "Task",
    "TaskResult",
    "TaskStatus",
    "BaseAgent",
    "AgentType",
]
