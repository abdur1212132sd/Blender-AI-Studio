# connection_manager.py
"""Connection manager for the Blender Connector SDK.

Responsible for establishing and maintaining a secure WebSocket connection to a running Blender
instance, handling reconnection, TLS, and authentication token exchange.

The manager is used by higher‑level services such as ``ConnectorManager`` and
``SessionManager``.
"""

import asyncio
import json
import logging
import ssl
from typing import Optional
from urllib.parse import urlparse

import websockets
from websockets import WebSocketClientProtocol

logger = logging.getLogger(__name__)

class ConnectionError(RuntimeError):
    """Raised when the connector cannot establish a connection."""

class ConnectionManager:
    """Manage a single persistent WebSocket connection to Blender.

    The connection is lazy‑initialized; ``connect`` must be called before any
    send/receive operation.  Automatic reconnection is performed when the
    underlying socket is closed unexpectedly.
    """

    def __init__(self, address: str, auth_token: str, ssl_verify: bool = True):
        self.address = address
        self.auth_token = auth_token
        self.ssl_verify = ssl_verify
        self._ws: Optional[WebSocketClientProtocol] = None
        self._lock = asyncio.Lock()
        self._connected_event = asyncio.Event()

    async def _create_ssl_context(self) -> Optional[ssl.SSLContext]:
        parsed = urlparse(self.address)
        if parsed.scheme != "wss":
            return None
        ctx = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
        if not self.ssl_verify:
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
        return ctx

    async def connect(self) -> None:
        """Establish the WebSocket connection.

        This method is idempotent – if a connection already exists, it returns
        immediately.  It performs an authentication handshake by sending a JSON
        payload containing the JWT ``auth_token``.
        """
        async with self._lock:
            if self._ws and not self._ws.closed:
                self._connected_event.set()
                return
            ssl_ctx = await self._create_ssl_context()
            try:
                logger.info("Connecting to Blender at %s", self.address)
                self._ws = await websockets.connect(
                    self.address,
                    ssl=ssl_ctx,
                    max_size=None,  # allow large binary payloads
                    ping_interval=None,  # heartbeat handled separately
                )
                # Perform simple auth handshake
                await self._ws.send(json.dumps({"type": "auth", "token": self.auth_token}))
                # Await confirmation – the server should reply with {'status': 'ok'}
                reply_raw = await asyncio.wait_for(self._ws.recv(), timeout=5)
                reply = json.loads(reply_raw)
                if reply.get("status") != "ok":
                    raise ConnectionError(f"Authentication failed: {reply}")
                self._connected_event.set()
                logger.info("Connected and authenticated to Blender")
            except Exception as exc:
                self._connected_event.clear()
                logger.exception("Failed to connect to Blender: %s", exc)
                raise ConnectionError(str(exc)) from exc

    async def disconnect(self) -> None:
        """Close the underlying websocket gracefully."""
        async with self._lock:
            if self._ws and not self._ws.closed:
                await self._ws.close()
            self._ws = None
            self._connected_event.clear()
            logger.info("Disconnected from Blender")

    async def _ensure_connected(self) -> WebSocketClientProtocol:
        if not self._connected_event.is_set():
            await self.connect()
        assert self._ws is not None, "WebSocket should be populated after connect"
        return self._ws

    async def send(self, message: dict) -> None:
        """Send a JSON‑serialisable message to Blender.

        The method ensures the connection is alive; if a ``ConnectionClosed``
        exception occurs, it attempts a single reconnection before propagating
        the error.
        """
        ws = await self._ensure_connected()
        payload = json.dumps(message)
        try:
            await ws.send(payload)
        except websockets.ConnectionClosed:
            logger.warning("WebSocket closed unexpectedly, reconnecting…")
            await self.connect()
            ws = await self._ensure_connected()
            await ws.send(payload)

    async def recv(self) -> dict:
        """Receive a JSON‑encoded message from Blender.

        Returns the decoded dictionary.  If the connection drops, a reconnection
        attempt is made and the next message is returned.
        """
        ws = await self._ensure_connected()
        try:
            raw = await ws.recv()
        except websockets.ConnectionClosed:
            logger.warning("WebSocket closed on recv, reconnecting…")
            await self.connect()
            ws = await self._ensure_connected()
            raw = await ws.recv()
        return json.loads(raw)

    async def ping(self) -> None:
        """Send a lightweight ping frame (WebSocket protocol ping)."""
        ws = await self._ensure_connected()
        try:
            await ws.ping()
        except Exception:
            # If ping fails we trigger a reconnect on the next operation
            logger.exception("Ping failed, will reconnect on next use")
            await self.disconnect()

    # Context manager helpers for ``async with`` usage
    async def __aenter__(self):
        await self.connect()
        return self

    async def __aexit__(self, exc_type, exc, tb):
        await self.disconnect()
        return False
