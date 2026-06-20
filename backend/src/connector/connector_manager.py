# connector_manager.py
"""High‑level manager that glues together the Blender Connector SDK components.

It provides a convenient façade for the rest of the system (Director, Planner,
Execution Engine, etc.) to interact with Blender – creating sessions, sending
commands, transferring files, and receiving events/logs.
"""

import asyncio
import logging
from typing import Any, Dict, Optional

from .connection_manager import ConnectionManager
from .heartbeat_manager import HeartbeatManager
from .session_manager import SessionManager
from .file_transfer import FileTransferService
from .screenshot_service import ScreenshotService
from .log_service import LogService
from .event_manager import EventManager

logger = logging.getLogger(__name__)

class ConnectorManager:
    """Facade wrapping all low‑level services of the Blender connector.

    The manager is instantiated once (singleton style) and holds references to
    the concrete service objects.  Higher‑level agents use this class to perform
    operations without dealing with individual managers.
    """

    def __init__(self, address: str, auth_token: str, ssl_verify: bool = True):
        self.connection = ConnectionManager(address, auth_token, ssl_verify)
        self.heartbeat = HeartbeatManager(self.connection)
        self.session = SessionManager(self.connection)
        self.file_transfer = FileTransferService(self.connection)
        self.screenshot = ScreenshotService(self.connection)
        self.log = LogService(self.connection)
        self.event = EventManager(self.connection)

    async def start(self) -> None:
        """Initialize all services.

        This establishes the underlying WebSocket connection and starts the
        background heartbeat task.
        """
        await self.connection.connect()
        await self.heartbeat.start()
        logger.info("ConnectorManager started and ready")

    async def stop(self) -> None:
        """Gracefully shut down all services."""
        await self.heartbeat.stop()
        await self.connection.disconnect()
        logger.info("ConnectorManager stopped")

    # ---- Convenience wrappers ------------------------------------------------
    async def create_session(self, user_id: int) -> Dict[str, Any]:
        return await self.session.create(user_id)

    async def send_command(self, session_id: int, command: str, args: Optional[Dict[str, Any]] = None) -> Any:
        return await self.session.send_command(session_id, command, args or {})

    async def upload_file(self, session_id: int, file_path: str) -> Any:
        return await self.file_transfer.upload(session_id, file_path)

    async def download_file(self, session_id: int, file_id: int, dest_path: str) -> Any:
        return await self.file_transfer.download(session_id, file_id, dest_path)

    async def get_screenshot(self, session_id: int) -> bytes:
        return await self.screenshot.capture(session_id)

    async def stream_logs(self, session_id: int):
        async for entry in self.log.stream(session_id):
            yield entry

    async def stream_events(self, session_id: int):
        async for ev in self.event.stream(session_id):
            yield ev
