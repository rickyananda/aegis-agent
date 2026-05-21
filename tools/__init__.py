"""
AEGIS Tools Module
Tool abstractions and implementations.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional, Any, Dict


@dataclass
class ToolResult:
    """Result of a tool execution."""
    success: bool
    output: Optional[str] = None
    error: Optional[str] = None
    metadata: Dict[str, Any] = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


class Tool(ABC):
    """Base class for all AEGIS tools."""
    
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
    
    @abstractmethod
    async def execute(self, **kwargs) -> ToolResult:
        """Execute the tool with given parameters."""
        pass
    
    def __repr__(self):
        return f"<Tool: {self.name}>"


# Tool registry
_TOOL_REGISTRY: Dict[str, type] = {}


def register_tool(name: str):
    """Decorator to register a tool class."""
    def decorator(cls):
        _TOOL_REGISTRY[name] = cls
        return cls
    return decorator


def get_tool(name: str, **kwargs) -> Optional[Tool]:
    """Get a tool instance by name."""
    if name in _TOOL_REGISTRY:
        return _TOOL_REGISTRY[name](**kwargs)
    return None


def list_tools() -> list:
    """List all registered tool names."""
    return list(_TOOL_REGISTRY.keys())
