from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, func
from sqlalchemy.orm import relationship
from datetime import datetime
from src.db.session import Base

class Connector(Base):
    __tablename__ = "connectors"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    address = Column(String, nullable=False)  # e.g., ws://host:port
    auth_token = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    sessions = relationship("ConnectorSession", back_populates="connector")

class ConnectorSession(Base):
    __tablename__ = "connector_sessions"
    id = Column(Integer, primary_key=True, index=True)
    connector_id = Column(Integer, ForeignKey("connectors.id"), nullable=False)
    user_id = Column(Integer, nullable=False)  # link to system user
    token = Column(String, nullable=False)  # session token
    last_heartbeat = Column(DateTime(timezone=True), default=datetime.utcnow)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    connector = relationship("Connector", back_populates="sessions")
    logs = relationship("ConnectorLog", back_populates="session")
    events = relationship("ConnectorEvent", back_populates="session")

class ConnectorLog(Base):
    __tablename__ = "connector_logs"
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("connector_sessions.id"), nullable=False)
    level = Column(String, nullable=False)
    message = Column(Text, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    session = relationship("ConnectorSession", back_populates="logs")

class ConnectorEvent(Base):
    __tablename__ = "connector_events"
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("connector_sessions.id"), nullable=False)
    event_type = Column(String, nullable=False)
    payload = Column(Text, nullable=True)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    session = relationship("ConnectorSession", back_populates="events")

class FileTransferRecord(Base):
    __tablename__ = "file_transfer_records"
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("connector_sessions.id"), nullable=False)
    filename = Column(String, nullable=False)
    direction = Column(String, nullable=False)  # 'upload' or 'download'
    status = Column(String, nullable=False)  # 'pending', 'in_progress', 'completed', 'failed'
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    session = relationship("ConnectorSession")
