"""Minimal multiplayer room relay scaffold. Not production-hardened."""
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from typing import Dict, Set
import json

app = FastAPI(title="After The Fall Multiplayer API")
rooms: Dict[str, Set[WebSocket]] = {}

@app.get("/health")
async def health():
    return {"status": "ok", "service": "after-the-fall-dev-server"}

@app.websocket("/ws/{room_id}/{player_id}")
async def room_socket(websocket: WebSocket, room_id: str, player_id: str):
    await websocket.accept()
    room = rooms.setdefault(room_id, set())
    room.add(websocket)
    try:
        await websocket.send_text(json.dumps({"type": "welcome", "player_id": player_id, "room": room_id}))
        while True:
            message = await websocket.receive_text()
            # Development relay only. Production server must validate every event,
            # own the game simulation, enforce rate limits, and authenticate players.
            payload = json.dumps({"type": "peer_event", "player_id": player_id, "payload": message})
            stale = []
            for peer in list(room):
                if peer is websocket:
                    continue
                try:
                    await peer.send_text(payload)
                except Exception:
                    stale.append(peer)
            for peer in stale:
                room.discard(peer)
    except WebSocketDisconnect:
        room.discard(websocket)
        if not room:
            rooms.pop(room_id, None)
