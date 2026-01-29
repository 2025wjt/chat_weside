from typing import Dict, List
from fastapi import WebSocket
import json


class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, List[Dict]] = {}

    async def connect(self, user_id: str, room: str, websocket: WebSocket):
        if room not in self.active_connections:
            self.active_connections[room] = []
        self.active_connections[room].append(
            {"user_id": user_id, "websocket": websocket}
        )

    async def disconnect(self, room: str, websocket: WebSocket):
        if room in self.active_connections:
            self.active_connections[room] = [
                conn
                for conn in self.active_connections[room]
                if conn["websocket"] != websocket
            ]

    async def send_personal_message(self, message: dict, websocket: WebSocket):
        await websocket.send_json(message)

    async def broadcast(self, message: dict, room: str):
        if room in self.active_connections:
            disconnected = []
            for connection in self.active_connections[room]:
                try:
                    await connection["websocket"].send_json(message)
                except:
                    disconnected.append(connection["websocket"])

            for ws in disconnected:
                await self.disconnect(room, ws)

    def get_online_users(self, room: str) -> List[str]:
        if room in self.active_connections:
            return [conn["user_id"] for conn in self.active_connections[room]]
        return []


manager = ConnectionManager()
