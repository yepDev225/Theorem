from typing import Dict, List
from fastapi import WebSocket
import json
import asyncio
from loguru import logger

class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, WebSocket] = {}
        self.game_rooms: Dict[str, List[str]] = {}
    
    async def connect(self, websocket: WebSocket, user_id: str):
        await websocket.accept()
        self.active_connections[user_id] = websocket
        logger.info(f"User {user_id} connected via WebSocket")
    
    def disconnect(self, user_id: str):
        if user_id in self.active_connections:
            del self.active_connections[user_id]
            logger.info(f"User {user_id} disconnected")
    
    async def send_personal_message(self, message: dict, user_id: str):
        if user_id in self.active_connections:
            websocket = self.active_connections[user_id]
            await websocket.send_text(json.dumps(message))
    
    async def broadcast_to_room(self, room_id: str, message: dict):
        if room_id in self.game_rooms:
            tasks = []
            for user_id in self.game_rooms[room_id]:
                if user_id in self.active_connections:
                    tasks.append(
                        self.send_personal_message(message, user_id)
                    )
            if tasks:
                await asyncio.gather(*tasks, return_exceptions=True)

manager = ConnectionManager()