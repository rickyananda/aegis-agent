"""
AEGIS Orchestrator
Main orchestrator agent that coordinates all sub-agents.
"""

import time
import uuid
from typing import List, Optional, Dict, Any
from datetime import datetime

from .config import Config
from .task import Task, SubTask, TaskResult, TaskStatus
from .agent import BaseAgent, AgentType, AgentConfig


class Orchestrator:
    """
    Main orchestrator that decomposes tasks, delegates to sub-agents,
    and synthesizes results.
    """
    
    def __init__(self, config: Config, logger=None):
        self.config = config
        self.logger = logger
        self.agents: Dict[AgentType, BaseAgent] = {}
        self._init_agents()
    
    def _init_agents(self):
        """Initialize specialized sub-agents."""
        # Agent initialization will be implemented with actual model integrations
        pass
    
    def decompose_task(self, task_description: str) -> List[SubTask]:
        """
        Decompose a complex task into dependency-aware sub-tasks.
        
        Uses chain-of-thought reasoning to:
        1. Identify the main components of the task
        2. Determine which agent type is best for each component
        3. Map dependencies between sub-tasks
        4. Identify parallelization opportunities
        """
        # This will use the LLM to perform actual task decomposition
        # For now, return a placeholder structure
        subtasks = [
            SubTask(
                id=1,
                description=f"Analyze and understand: {task_description}",
                agent_type=AgentType.RESEARCH.value,
            ),
            SubTask(
                id=2,
                description="Execute main task logic",
                agent_type=AgentType.CODE.value,
                dependencies=[1],
            ),
            SubTask(
                id=3,
                description="Validate and verify results",
                agent_type=AgentType.SECURITY.value,
                dependencies=[2],
            ),
        ]
        return subtasks
    
    async def execute(self, task_description: str) -> TaskResult:
        """
        Execute a complete task workflow.
        
        1. Create task object
        2. Decompose into sub-tasks
        3. Execute sub-tasks respecting dependencies
        4. Synthesize results
        5. Return final result
        """
        task = Task(description=task_description)
        task.status = TaskStatus.IN_PROGRESS
        task.started_at = datetime.now()
        
        start_time = time.time()
        
        try:
            # Decompose task
            task.subtasks = self.decompose_task(task_description)
            
            # Execute sub-tasks
            for subtask in task.subtasks:
                # Wait for dependencies
                await self._wait_for_dependencies(subtask, task.subtasks)
                
                # Execute sub-task
                subtask.status = TaskStatus.IN_PROGRESS
                try:
                    result = await self._execute_subtask(subtask, task)
                    subtask.result = result
                    subtask.status = TaskStatus.COMPLETED
                except Exception as e:
                    subtask.error = str(e)
                    subtask.status = TaskStatus.FAILED
                    raise
            
            # Synthesize results
            output = self._synthesize_results(task)
            
            task.status = TaskStatus.COMPLETED
            task.completed_at = datetime.now()
            
            return TaskResult(
                task_id=task.id,
                status=TaskStatus.COMPLETED,
                output=output,
                duration=time.time() - start_time,
                agents_used=len(self.agents),
                tool_calls=0,  # Track actual tool calls
                subtask_results=task.subtasks,
            )
            
        except Exception as e:
            task.status = TaskStatus.FAILED
            task.completed_at = datetime.now()
            
            return TaskResult(
                task_id=task.id,
                status=TaskStatus.FAILED,
                output="",
                duration=time.time() - start_time,
                agents_used=0,
                tool_calls=0,
                error=str(e),
                subtask_results=task.subtasks,
            )
    
    async def _wait_for_dependencies(self, subtask: SubTask, all_subtasks: List[SubTask]):
        """Wait for all dependencies of a sub-task to complete."""
        for dep_id in subtask.dependencies:
            dep_task = next((s for s in all_subtasks if s.id == dep_id), None)
            if dep_task and dep_task.status != TaskStatus.COMPLETED:
                # In a real implementation, this would be async waiting
                pass
    
    async def _execute_subtask(self, subtask: SubTask, task: Task) -> str:
        """Execute a single sub-task with the appropriate agent."""
        agent_type = AgentType(subtask.agent_type)
        agent = self.agents.get(agent_type)
        
        if not agent:
            raise ValueError(f"No agent available for type: {agent_type}")
        
        context = {
            "task_description": task.description,
            "previous_results": [
                {"id": s.id, "result": s.result}
                for s in task.subtasks
                if s.status == TaskStatus.COMPLETED
            ]
        }
        
        return await agent.execute(subtask.description, context)
    
    def _synthesize_results(self, task: Task) -> str:
        """
        Synthesize results from all sub-tasks into a coherent output.
        
        This will use the LLM to:
        1. Review all sub-task results
        2. Identify key findings and outputs
        3. Generate a comprehensive summary
        4. Highlight any issues or recommendations
        """
        results = []
        for subtask in task.subtasks:
            if subtask.result:
                results.append(f"## {subtask.description}\n\n{subtask.result}")
        
        return "\n\n---\n\n".join(results)
