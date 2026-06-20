import asyncio
from typing import Callable, Dict, List, Any
from collections import defaultdict

class CommunicationBus:
    """In‑memory async publish/subscribe bus for inter‑agent messages.

    Listeners register a coroutine callback that receives ``payload`` when a
    message is published to a specific ``agent_id``.  The bus stores messages in
    the database via :class:`AgentMessageModel` (handled by the caller) but also
    provides an in‑process async dispatch for low‑latency communication.
    """

    def __init__(self):
        # Mapping: agent_id -> list of async callbacks
        self._subscribers: Dict[int, List[Callable[[Dict[str, Any]], Any]]] = defaultdict(list)
        self._lock = asyncio.Lock()

    async def subscribe(self, agent_id: int, callback: Callable[[Dict[str, Any]], Any]) -> None:
        async with self._lock:
            self._subscribers[agent_id].append(callback)

    async def unsubscribe(self, agent_id: int, callback: Callable[[Dict[str, Any]], Any]) -> None:
        async with self._lock:
            if callback in self._subscribers.get(agent_id, []):
                self._subscribers[agent_id].remove(callback)

    async def publish(self, agent_id: int, payload: Dict[str, Any]) -> None:
        """Publish ``payload`` to all subscribers of ``agent_id``.

        The method does not block on subscriber execution; each callback is
        scheduled as a separate task.
        """
        async with self._lock:
            callbacks = list(self._subscribers.get(agent_id, []))
        for cb in callbacks:
            # schedule without awaiting to avoid blocking other subscribers
            asyncio.create_task(cb(payload))
