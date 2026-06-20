import asyncio
import logging
from datetime import datetime, timedelta
from typing import Callable, Optional

from .connection_manager import ConnectionManager

_logger = logging.getLogger(__name__)

class HeartbeatManager:
    """Manages periodic heartbeat signals for a ConnectionManager.

    Sends a ping at a configurable interval. If a ping fails, the manager
    attempts to reconnect using the provided ``ConnectionManager``.
    """

    def __init__(
        self,
        connection_manager: ConnectionManager,
        interval_seconds: int = 30,
        on_missed: Optional[Callable[[Exception], None]] = None,
    ) -> None:
        self._conn = connection_manager
        self._interval = interval_seconds
        self._on_missed = on_missed
        self._task: Optional[asyncio.Task] = None
        self._stop_event = asyncio.Event()

    async def _run(self) -> None:
        _logger.debug("Heartbeat manager started with interval %s seconds", self._interval)
        while not self._stop_event.is_set():
            try:
                await self._conn.ping()
                _logger.debug("Heartbeat ping successful at %s", datetime.utcnow())
            except Exception as exc:
                _logger.warning("Heartbeat ping failed: %s", exc)
                if self._on_missed:
                    self._on_missed(exc)
                # Attempt reconnection
                try:
                    await self._conn.reconnect()
                    _logger.info("Reconnected after missed heartbeat")
                except Exception as recon_exc:
                    _logger.error("Reconnection attempt failed: %s", recon_exc)
            await asyncio.wait([self._stop_event.wait()], timeout=self._interval)

    def start(self) -> None:
        if self._task is None or self._task.done():
            self._task = asyncio.create_task(self._run())
            _logger.info("Heartbeat manager task started")

    async def stop(self) -> None:
        self._stop_event.set()
        if self._task:
            await self._task
            _logger.info("Heartbeat manager task stopped")
