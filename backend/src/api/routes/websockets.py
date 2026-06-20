from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from src.api.websockets.manager import manager

router = APIRouter()

@router.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    await manager.connect(websocket, client_id)
    try:
        while True:
            data = await websocket.receive_text()
            # Respond to ping (heartbeat)
            if data == "ping":
                await manager.send_personal_message({"type": "pong"}, client_id)
            else:
                # Handle incoming generic messages from client
                await manager.send_personal_message({"type": "ack", "received": data}, client_id)
    except WebSocketDisconnect:
        manager.disconnect(client_id)
