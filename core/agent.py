"""
AEGIS Agent Module
Base agent class and agent type definitions.
"""

from abc import ABC, abstractmethod
from enum import Enum
from typing import List, Optional, Dict, Any
from dataclasses import dataclass, field

from ..tools import Tool, ToolResult


class AgentType(Enum):
    """Types of specialized agents."""
    ORCHESTRATOR = "orchestrator"
    CODE = "code"
    SECURITY = "security"
    RESEARCH = "research"
    DATA = "data"


@dataclass
class AgentConfig:
    """Agent configuration."""
    agent_type: AgentType
    model: str = "mimo-v2.5-lite"
    max_tokens: int = 4096
    temperature: float = 0.7
    tools: List[str] = field(default_factory=list)
    timeout: int = 300
    max_retries: int = 3


class BaseAgent(ABC):
    """Base class for all AEGIS agents."""
    
    def __init__(self, config: AgentConfig, logger=None):
        self.config = config
        self.logger = logger
        self.tools: Dict[str, Tool] = {}
        self.context: List[Dict[str, Any]] = []
    
    @abstractmethod
    async def execute(self, task: str, context: Optional[Dict[str, Any]] = None) -> str:
        """Execute a task and return the result."""
        pass
    
    @abstractmethod
    def decompose_task(self, task: str) -> List[str]:
        """Decompose a task into sub-tasks."""
        pass
    
    def register_tool(self, name: str, tool: Tool):
        """Register a tool for this agent."""
        self.tools[name] = tool
    
    def add_context(self, role: str, content: str):
        """Add context to the agent's conversation history."""
        self.context.append({"role": role, "content": content})
    
    async def use_tool(self, tool_name: str, **kwargs) -> ToolResult:
        """Use a registered tool."""
        if tool_name not in self.tools:
            return ToolResult(
                success=False,
                output=None,
                error=f"Tool '{tool_name}' not registered"
            )
        
        tool = self.tools[tool_name]
        try:
            result = await tool.execute(**kwargs)
            return result
        except Exception as e:
            return ToolResult(
                success=False,
                output=None,
                error=str(e)
            )
