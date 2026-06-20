import asyncio
import json
import uuid
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, List

from fastapi import WebSocket, WebSocketDisconnect
from sqlalchemy.orm import Session

from src.connector.connector_models import (
    Connection,
    SessionRecord,
    Heartbeat,
    FileTransferRecord,
    ScreenshotRecord,
    LogRecord,
    EventRecord,
)
from src.db.session import get_db
from src.core.security import create_access_token, decode_access_token
from src.core.config import settings

class BlenderConnector:
    """High‑level manager exposing the connector SDK functionality.

    It coordinates lower‑level managers (connection, session, heartbeat, etc.) and
    provides async APIs for the FastAPI routes.
    """

    def __init__(self, db: Session):
        self.db = db
        self.connections: Dict[str, Connection] = {}
        self.sessions: Dict[str, SessionRecord] = {}
        self._heartbeat_tasks: Dict[str, asyncio.Task] = {}

    # ---------------------------------------------------------------------
    # Authentication & Token handling
    # ---------------------------------------------------------------------
    async def authenticate(self, username: str, password: str) -> str:
        # In a real system credentials would be verified against a user table.
        # For the purpose of this SDK we accept any non‑empty credentials.
        if not username or not password:
            raise ValueError("Invalid credentials")
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        token = create_access_token(subject=username, expires_delta=access_token_expires)
        return token

    def get_user_from_token(self, token: str) -> Optional[str]:
        payload = decode_access_token(token)
        if payload is None:
            return None
        return payload.get("sub")

    # ---------------------------------------------------------------------
    # Connection handling
    # ---------------------------------------------------------------------
    async def open_connection(self, client_id: str, websocket: WebSocket) -> Connection:
        await websocket.accept()
        connection = Connection(
            id=client_id,
            status="active",
            last_heartbeat=datetime.utcnow(),
        )
        self.db.add(connection)
        self.db.commit()
        self.db.refresh(connection)
        self.connections[client_id] = connection
        return connection

    async def close_connection(self, client_id: str) -> None:
        conn = self.connections.pop(client_id, None)
        if conn:
            conn.status = "closed"
            self.db.commit()

    # ---------------------------------------------------------------------
    # Session management
    # ---------------------------------------------------------------------
    async def start_session(self, client_id: str) -> SessionRecord:
        session = SessionRecord(
            id=str(uuid.uuid4()),
            connection_id=client_id,
            started_at=datetime.utcnow(),
            status="running",
        )
        self.db.add(session)
        self.db.commit()
        self.db.refresh(session)
        self.sessions[session.id] = session
        return session

    async def end_session(self, session_id: str) -> None:
        session = self.sessions.pop(session_id, None)
        if session:
            session.ended_at = datetime.utcnow()
            session.status = "finished"
            self.db.commit()

    # ---------------------------------------------------------------------
    # Heartbeat monitoring
    # ---------------------------------------------------------------------
    async def _heartbeat_worker(self, client_id: str):
        while True:
            await asyncio.sleep(settings.HEARTBEAT_INTERVAL_SECONDS)
            conn = self.connections.get(client_id)
            if not conn:
                break
            hb = Heartbeat(
                connection_id=client_id,
                timestamp=datetime.utcnow(),
                status="alive",
            )
            self.db.add(hb)
            conn.last_heartbeat = datetime.utcnow()
            self.db.commit()

    async def start_heartbeat(self, client_id: str) -> None:
        task = asyncio.create_task(self._heartbeat_worker(client_id))
        self._heartbeat_tasks[client_id] = task

    async def stop_heartbeat(self, client_id: str) -> None:
        task = self._heartbeat_tasks.pop(client_id, None)
        if task:
            task.cancel()
            try:
                await task
            except asyncio.CancelledError:
                pass

    # ---------------------------------------------------------------------
    # File transfer utilities
    # ---------------------------------------------------------------------
    async def upload_file(self, session_id: str, filename: str, content: bytes) -> FileTransferRecord:
        record = FileTransferRecord(
            id=str(uuid.uuid4()),
            session_id=session_id,
            filename=filename,
            direction="upload",
            size=len(content),
            timestamp=datetime.utcnow(),
        )
        self.db.add(record)
        self.db.commit()
        self.db.refresh(record)
        # In a real implementation the file would be stored, e.g., in GCS.
        return record

    async def download_file(self, session_id: str, file_id: str) -> bytes:
        # Placeholder: return empty bytes. Real storage retrieval would occur here.
        return b""

    # ---------------------------------------------------------------------
    # Screenshot service
    # ---------------------------------------------------------------------
    async def capture_screenshot(self, session_id: str, image_bytes: bytes) -> ScreenshotRecord:
        record = ScreenshotRecord(
            id=str(uuid.uuid4()),
            session_id=session_id,
            image_data=image_bytes,
            timestamp=datetime.utcnow(),
        )
        self.db.add(record)
        self.db.commit()
        self.db.refresh(record)
        return record

    # ---------------------------------------------------------------------
    # Log streaming
    # ---------------------------------------------------------------------
    async def push_log(self, session_id: str, level: str, message: str) -> LogRecord:
        log = LogRecord(
            id=str(uuid.uuid4()),
            session_id=session_id,
            level=level,
            message=message,
            timestamp=datetime.utcnow(),
        )
        self.db.add(log)
        self.db.commit()
        self.db.refresh(log)
        return log

    # ---------------------------------------------------------------------
    # Event streaming
    # ---------------------------------------------------------------------
    async def emit_event(self, session_id: str, event_type: str, payload: Dict[str, Any]) -> EventRecord:
        ev = EventRecord(
            id=str(uuid.uuid4()),
            session_id=session_id,
            event_type=event_type,
            payload=json.dumps(payload),
            timestamp=datetime.utcnow(),
        )
        self.db.add(ev)
        self.db.commit()
        self.db.refresh(ev)
        return ev

    # ---------------------------------------------------------------------
    # Command dispatch (to Blender client)
    # ---------------------------------------------------------------------
    async def send_command(self, websocket: WebSocket, command: str, arguments: Optional[Dict[str, Any]] = None) -> None:
        payload = {"command": command, "arguments": arguments or {}}
        await websocket.send_text(json.dumps(payload))

    # ---------------------------------------------------------------------
    # Cleanup helpers
    # ---------------------------------------------------------------------
    async def cleanup_client(self, client_id: str) -> None:
        await self.stop_heartbeat(client_id)
        await self.close_connection(client_id)
        # Remove any stray sessions related to this client
        for sid, sess in list(self.sessions.items()):
            if sess.connection_id == client_id:
                await self.end_session(sid)
