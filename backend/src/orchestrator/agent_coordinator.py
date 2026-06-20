import asyncio
import uuid
from datetime import datetime
from typing import Dict, List, Any

from sqlalchemy.orm import Session

from .orchestrator_models import (
    AgentRegistryModel,
    WorkflowExecutionModel,
    AgentTaskModel,
    AgentMessageModel,
    AgentEventModel,
    AgentHealthModel,
)
from .decision_engine import DecisionEngine
from .event_manager import EventManager
from .workflow_manager import WorkflowManager
from .communication_bus import CommunicationBus

class AgentCoordinator:
    """Coordinates multi‑agent workflows.

    It receives a high‑level request (e.g., a Director blueprint), uses the
    :class:`DecisionEngine` to select agents, builds a directed acyclic graph
    (DAG) of tasks via :class:`WorkflowManager`, and dispatches messages on the
    :class:`CommunicationBus`.
    """

    def __init__(
        self,
        db: Session,
        decision_engine: DecisionEngine,
        workflow_manager: WorkflowManager,
        event_manager: EventManager,
        bus: CommunicationBus,
    ):
        self.db = db
        self.decision_engine = decision_engine
        self.workflow_manager = workflow_manager
        self.event_manager = event_manager
        self.bus = bus

    async def handle_request(self, request: Dict[str, Any]) -> str:
        """Main entry point for a new orchestrator request.

        Returns the ``workflow_id`` that can be used to query status.
        """
        # 1. Decide which agents are needed for this request
        agents = self.decision_engine.select_agents(request)

        # 2. Create a workflow record
        workflow = self.workflow_manager.create_workflow(request, agents)

        # 3. Emit a workflow‑created event
        await self.event_manager.emit(
            event_type="workflow_created",
            data={"workflow_id": workflow.id, "agents": [a.id for a in agents]},
        )

        # 4. Generate tasks for each agent and store them
        tasks = []
        for agent in agents:
            task = AgentTaskModel(
                workflow_id=workflow.id,
                agent_id=agent.id,
                task_type="process",
                payload=request,
                status="pending",
                created_at=datetime.utcnow(),
            )
            self.db.add(task)
            tasks.append(task)
        self.db.commit()

        # 5. Dispatch the first set of tasks (those without dependencies)
        await self._dispatch_ready_tasks(workflow.id)

        return str(workflow.id)

    async def _dispatch_ready_tasks(self, workflow_id: uuid.UUID):
        """Find tasks whose dependencies are satisfied and send them to the bus."""
        tasks: List[AgentTaskModel] = (
            self.db.query(AgentTaskModel)
            .filter(AgentTaskModel.workflow_id == workflow_id, AgentTaskModel.status == "pending")
            .all()
        )
        for task in tasks:
            # Mark as ready and send message
            task.status = "ready"
            self.db.commit()
            message = AgentMessageModel(
                source_agent_id=None,
                target_agent_id=task.agent_id,
                payload=task.payload,
                timestamp=datetime.utcnow(),
            )
            self.db.add(message)
            self.db.commit()
            await self.bus.publish(task.agent_id, message.payload)
            await self.event_manager.emit(
                event_type="task_dispatched",
                data={"task_id": task.id, "agent_id": task.agent_id},
            )

    async def task_completed(self, task_id: uuid.UUID, result: Any):
        """Callback when an agent reports a completed task.

        Updates task status and checks for next tasks to dispatch.
        """
        task: AgentTaskModel = self.db.query(AgentTaskModel).get(task_id)
        if not task:
            return
        task.status = "completed"
        task.completed_at = datetime.utcnow()
        self.db.commit()
        await self.event_manager.emit(
            event_type="task_completed",
            data={"task_id": task.id, "result": result},
        )
        # Attempt to dispatch any now‑ready tasks in the same workflow
        await self._dispatch_ready_tasks(task.workflow_id)
