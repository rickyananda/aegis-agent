"""
AEGIS Task Module
Task representation and result types.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional, List, Any
from datetime import datetime


class TaskStatus(Enum):
    """Task execution status."""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass
class SubTask:
    """A decomposed sub-task."""
    id: int
    description: str
    agent_type: str
    dependencies: List[int] = field(default_factory=list)
    status: TaskStatus = TaskStatus.PENDING
    result: Optional[str] = None
    error: Optional[str] = None


@dataclass
class Task:
    """A complete task to be executed."""
    description: str
    id: str = field(default_factory=lambda: f"task_{datetime.now().strftime('%Y%m%d_%H%M%S')}")
    subtasks: List[SubTask] = field(default_factory=list)
    status: TaskStatus = TaskStatus.PENDING
    created_at: datetime = field(default_factory=datetime.now)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None


@dataclass
class TaskResult:
    """Result of task execution."""
    task_id: str
    status: TaskStatus
    output: str
    duration: float  # seconds
    agents_used: int
    tool_calls: int
    subtask_results: List[SubTask] = field(default_factory=list)
    error: Optional[str] = None
    metadata: dict = field(default_factory=dict)
