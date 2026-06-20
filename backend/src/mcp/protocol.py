# protocol.py
"""MCP protocol definitions using Pydantic models.

Defines the message envelope and concrete request/response shapes exchanged over
WebSocket or HTTP.
"""

from enum import Enum
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field

class MessageType(str, Enum):
    REQUEST = "request"
    RESPONSE = "response"
    EVENT = "event"
    HEARTBEAT = "heartbeat"

class MCPMessage(BaseModel):
    """Base envelope for all MCP communications."""

    type: MessageType = Field(..., description="Message category")
    request_id: Optional[str] = Field(None, description="Client‑generated ID for matching response")
    payload: Dict[str, Any] = Field(default_factory=dict, description="Message‑specific data")

class ToolExecuteRequest(BaseModel):
    tool_name: str
    args: Dict[str, Any] = Field(default_factory=dict)

class ToolExecuteResponse(BaseModel):
    success: bool
    result: Optional[Any] = None
    error: Optional[str] = None

class SessionCreateRequest(BaseModel):
    client_id: str
    metadata: Optional[Dict[str, Any]] = None

class SessionCreateResponse(BaseModel):
    session_id: str
    expires_at: Optional[str] = None

class EventMessage(BaseModel):
    event_type: str
    data: Dict[str, Any]

# Additional models can be added as needed.
