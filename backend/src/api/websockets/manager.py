import asyncio
import json
from typing import Dict, List
from fastapi import WebSocket, WebSocketDisconnect

class ConnectionManager:
    def __init__(self):
        # Maps client_id to WebSocket
        self.active_connections: Dict[str, WebSocket] = {}

    async def connect(self, websocket: WebSocket, client_id: str):
        await websocket.accept()
        self.active_connections[client_id] = websocket
        # Send an immediate connection success message
        await self.send_personal_message(
            {"type": "connection", "status": "connected", "client_id": client_id}, 
            client_id
        )

    def disconnect(self, client_id: str):
        if client_id in self.active_connections:
            del self.active_connections[client_id]

    async def send_personal_message(self, message: dict, client_id: str):
        if client_id in self.active_connections:
            try:
                await self.active_connections[client_id].send_text(json.dumps(message))
            except Exception:
                self.disconnect(client_id)

    async def broadcast(self, message: dict):
        text_message = json.dumps(message)
        dead_clients = []
        for client_id, connection in self.active_connections.items():
            try:
                await connection.send_text(text_message)
            except Exception:
                dead_clients.append(client_id)
                
        for client_id in dead_clients:
            self.disconnect(client_id)

manager = ConnectionManager()
