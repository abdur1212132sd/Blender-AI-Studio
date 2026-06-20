import enum
from datetime import datetime
from typing import Any, Dict, List, Optional

from sqlalchemy import Boolean, Column, DateTime, Enum, ForeignKey, Integer, JSON, String, Text
from sqlalchemy.orm import relationship

from ..db.session import Base

class AgentStatusEnum(str, enum.Enum):
    healthy = "healthy"
    degraded = "degraded"
    down = "down"

class TaskStatusEnum(str, enum.Enum):
    pending = "pending"
    waiting = "waiting"
    ready = "ready"
    running = "running"
    paused = "paused"
    retrying = "retrying"
    failed = "failed"
    completed = "completed"

class AgentRegistryModel(Base):
    __tablename__ = "agent_registry"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    version = Column(String, nullable=False)
    capabilities = Column(JSON, nullable=False)  # list of capability strings
    endpoint = Column(String, nullable=False)  # HTTP endpoint for the agent
    registered_at = Column(DateTime(timezone=True), server_default=func.now())

    health = relationship("AgentHealthModel", back_populates="agent", uselist=False, cascade="all, delete-orphan")
    tasks = relationship("AgentTaskModel", back_populates="agent", cascade="all, delete-orphan")

class AgentHealthModel(Base):
    __tablename__ = "agent_health"

    id = Column(Integer, primary_key=True, index=True)
    agent_id = Column(Integer, ForeignKey("agent_registry.id", ondelete="CASCADE"), nullable=False, unique=True)
    status = Column(Enum(AgentStatusEnum), nullable=False, default=AgentStatusEnum.healthy)
    last_heartbeat = Column(DateTime(timezone=True), nullable=True)
    metrics = Column(JSON, nullable=True)

    agent = relationship("AgentRegistryModel", back_populates="health")

class WorkflowExecutionModel(Base):
    __tablename__ = "workflow_execution"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    status = Column(String, nullable=False)  # simple string for now (running, completed, failed)
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    ended_at = Column(DateTime(timezone=True), nullable=True)
    blueprint = Column(JSON, nullable=True)
    log = Column(Text, nullable=True)

    tasks = relationship("AgentTaskModel", back_populates="workflow", cascade="all, delete-orphan")
    events = relationship("AgentEventModel", back_populates="workflow", cascade="all, delete-orphan")

class AgentTaskModel(Base):
    __tablename__ = "agent_task"

    id = Column(Integer, primary_key=True, index=True)
    workflow_id = Column(Integer, ForeignKey("workflow_execution.id", ondelete="CASCADE"), nullable=False)
    agent_id = Column(Integer, ForeignKey("agent_registry.id", ondelete="SET NULL"), nullable=True)
    task_type = Column(String, nullable=False)
    payload = Column(JSON, nullable=False)
    status = Column(Enum(TaskStatusEnum), nullable=False, default=TaskStatusEnum.pending)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    started_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    result = Column(JSON, nullable=True)

    workflow = relationship("WorkflowExecutionModel", back_populates="tasks")
    agent = relationship("AgentRegistryModel", back_populates="tasks")

class AgentMessageModel(Base):
    __tablename__ = "agent_message"

    id = Column(Integer, primary_key=True, index=True)
    source_agent_id = Column(Integer, ForeignKey("agent_registry.id", ondelete="SET NULL"), nullable=True)
    target_agent_id = Column(Integer, ForeignKey("agent_registry.id", ondelete="SET NULL"), nullable=True)
    payload = Column(JSON, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

class AgentEventModel(Base):
    __tablename__ = "agent_event"

    id = Column(Integer, primary_key=True, index=True)
    workflow_id = Column(Integer, ForeignKey("workflow_execution.id", ondelete="CASCADE"), nullable=False)
    event_type = Column(String, nullable=False)
    data = Column(JSON, nullable=True)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

    workflow = relationship("WorkflowExecutionModel", back_populates="events")
