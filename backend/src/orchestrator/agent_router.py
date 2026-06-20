import asyncio
from typing import Dict, Any
from .agent_registry import AgentRegistry

class AgentRouter:
    """Routes tasks to appropriate agents based on capabilities and load.

    This is a lightweight implementation that queries the AgentRegistry for agents
    supporting a required capability and selects the one with the lowest load.
    """
    def __init__(self, registry: AgentRegistry):
        self.registry = registry
        # In‑memory load tracking (agent_id -> current tasks count)
        self._load: Dict[int, int] = {}
        self._load_lock = asyncio.Lock()

    async def register_task(self, agent_id: int):
        async with self._load_lock:
            self._load[agent_id] = self._load.get(agent_id, 0) + 1

    async def complete_task(self, agent_id: int):
        async with self._load_lock:
            if agent_id in self._load and self._load[agent_id] > 0:
                self._load[agent_id] -= 1

    async def route(self, capability: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Select the best agent for *capability* and forward *payload*.

        Returns the agent's response dict.
        """
        agents = self.registry.get_agents_by_capability(capability)
        if not agents:
            raise ValueError(f"No agents provide capability '{capability}'")
        # Simple load‑aware selection
        async with self._load_lock:
            agents_sorted = sorted(
                agents,
                key=lambda a: self._load.get(a.id, 0)
            )
        chosen = agents_sorted[0]
        # Record the task start
        await self.register_task(chosen.id)
        try:
            response = await chosen.handle(payload)
        finally:
            await self.complete_task(chosen.id)
        return response
