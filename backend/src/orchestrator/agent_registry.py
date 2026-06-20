import logging
from typing import List, Optional

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..db.session import get_db
from .orchestrator_models import AgentRegistryModel, AgentHealthModel, AgentStatusEnum

logger = logging.getLogger(__name__)

class AgentRegistry:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def register_agent(self, name: str, version: str, capabilities: List[str], endpoint: str) -> AgentRegistryModel:
        existing = self.db.query(AgentRegistryModel).filter(AgentRegistryModel.name == name).first()
        if existing:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Agent already registered")
        agent = AgentRegistryModel(
            name=name,
            version=version,
            capabilities=capabilities,
            endpoint=endpoint,
        )
        self.db.add(agent)
        self.db.commit()
        self.db.refresh(agent)
        # Create initial health entry
        health = AgentHealthModel(agent_id=agent.id, status=AgentStatusEnum.healthy)
        self.db.add(health)
        self.db.commit()
        logger.info("Registered new agent %s (id=%s)", name, agent.id)
        return agent

    def get_agent(self, agent_id: int) -> AgentRegistryModel:
        agent = self.db.query(AgentRegistryModel).filter(AgentRegistryModel.id == agent_id).first()
        if not agent:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Agent not found")
        return agent

    def list_agents(self) -> List[AgentRegistryModel]:
        return self.db.query(AgentRegistryModel).all()

    def deregister_agent(self, agent_id: int) -> None:
        agent = self.get_agent(agent_id)
        self.db.delete(agent)
        self.db.commit()
        logger.info("Deregistered agent %s", agent_id)
