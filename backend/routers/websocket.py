from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Query, HTTPException
from sqlalchemy.orm import Session
from backend.database.config import get_db
from backend.database.models import User, Message, Room
from backend.auth import decode_access_token
from backend.websocket_manager import manager
from datetime import datetime

router = APIRouter(tags=["websocket"])


async def get_current_user_from_token(token: str, db: Session = Depends(get_db)):
    payload = decode_access_token(token)
    if payload is None:
        return None

    user = db.query(User).filter(User.id == payload.get("user_id")).first()
    return user


@router.websocket("/ws")
async def websocket_endpoint(
    websocket: WebSocket,
    token: str = Query(...),
    room: str = Query(..., default="general"),
    db: Session = Depends(get_db),
):
    user = await get_current_user_from_token(token, db)
    if not user:
        await websocket.close(code=4001, reason="Invalid token")
        return

    await websocket.accept()
    await manager.connect(str(user.id), room, websocket)

    await manager.broadcast(
        {
            "type": "user_joined",
            "user_id": user.id,
            "username": user.username,
            "timestamp": datetime.utcnow().isoformat(),
        },
        room,
    )

    try:
        while True:
            data = await websocket.receive_json()

            if data["type"] == "message":
                db_room = db.query(Room).filter(Room.name == room).first()
                if not db_room:
                    continue

                message = Message(
                    sender_id=user.id, room_id=db_room.id, content=data["content"]
                )
                db.add(message)
                db.commit()
                db.refresh(message)

                await manager.broadcast(
                    {
                        "type": "message",
                        "id": message.id,
                        "sender_id": message.sender_id,
                        "username": user.username,
                        "content": message.content,
                        "timestamp": message.created_at.isoformat(),
                    },
                    room,
                )

            elif data["type"] == "typing":
                await manager.broadcast(
                    {"type": "typing", "user_id": user.id, "username": user.username},
                    room,
                )

    except WebSocketDisconnect:
        await manager.disconnect(room, websocket)
        await manager.broadcast(
            {
                "type": "user_left",
                "user_id": user.id,
                "username": user.username,
                "timestamp": datetime.utcnow().isoformat(),
            },
            room,
        )
