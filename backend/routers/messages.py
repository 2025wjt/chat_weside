from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import Optional, List
from backend.database.config import get_db
from backend.database.models import Message, User
from backend.auth import decode_access_token

security = HTTPBearer()
router = APIRouter(prefix="/api/messages", tags=["messages"])


async def get_current_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> int:
    token = credentials.credentials
    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
        )
    return payload.get("user_id")


class MessageResponse(BaseModel):
    id: int
    sender_id: int
    sender_username: str
    recipient_id: Optional[int]
    recipient_username: Optional[str]
    room_id: Optional[int]
    content: str
    file_url: Optional[str]
    is_read: bool
    created_at: str

    class Config:
        from_attributes = True


@router.get("/history", response_model=List[MessageResponse])
async def get_room_messages(
    room_id: int = Query(..., description="Room ID"),
    limit: int = Query(50, ge=1, le=100, description="Number of messages to return"),
    offset: int = Query(0, ge=0, description="Number of messages to skip"),
    current_user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    messages = (
        db.query(Message)
        .filter(Message.room_id == room_id)
        .order_by(Message.created_at.desc())
        .limit(limit)
        .offset(offset)
        .all()
    )

    result = []
    for msg in messages:
        sender = db.query(User).filter(User.id == msg.sender_id).first()
        recipient = (
            db.query(User).filter(User.id == msg.recipient_id).first()
            if msg.recipient_id
            else None
        )
        result.append(
            {
                "id": msg.id,
                "sender_id": msg.sender_id,
                "sender_username": sender.username if sender else "Unknown",
                "recipient_id": msg.recipient_id,
                "recipient_username": recipient.username if recipient else None,
                "room_id": msg.room_id,
                "content": msg.content,
                "file_url": msg.file_url,
                "is_read": msg.is_read,
                "created_at": msg.created_at.isoformat(),
            }
        )

    return result


@router.get("/direct", response_model=List[MessageResponse])
async def get_direct_messages(
    recipient_id: int = Query(..., description="Recipient user ID"),
    limit: int = Query(50, ge=1, le=100, description="Number of messages to return"),
    offset: int = Query(0, ge=0, description="Number of messages to skip"),
    current_user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    messages = (
        db.query(Message)
        .filter(
            (
                (Message.sender_id == current_user_id)
                & (Message.recipient_id == recipient_id)
            )
            | (
                (Message.sender_id == recipient_id)
                & (Message.recipient_id == current_user_id)
            )
        )
        .order_by(Message.created_at.desc())
        .limit(limit)
        .offset(offset)
        .all()
    )

    result = []
    for msg in messages:
        sender = db.query(User).filter(User.id == msg.sender_id).first()
        recipient = (
            db.query(User).filter(User.id == msg.recipient_id).first()
            if msg.recipient_id
            else None
        )
        result.append(
            {
                "id": msg.id,
                "sender_id": msg.sender_id,
                "sender_username": sender.username if sender else "Unknown",
                "recipient_id": msg.recipient_id,
                "recipient_username": recipient.username if recipient else None,
                "room_id": msg.room_id,
                "content": msg.content,
                "file_url": msg.file_url,
                "is_read": msg.is_read,
                "created_at": msg.created_at.isoformat(),
            }
        )

    return result


@router.get("/unread", response_model=List[MessageResponse])
async def get_unread_messages(
    current_user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    messages = (
        db.query(Message)
        .filter(Message.recipient_id == current_user_id, Message.is_read == False)
        .order_by(Message.created_at.desc())
        .all()
    )

    result = []
    for msg in messages:
        sender = db.query(User).filter(User.id == msg.sender_id).first()
        recipient = (
            db.query(User).filter(User.id == msg.recipient_id).first()
            if msg.recipient_id
            else None
        )
        result.append(
            {
                "id": msg.id,
                "sender_id": msg.sender_id,
                "sender_username": sender.username if sender else "Unknown",
                "recipient_id": msg.recipient_id,
                "recipient_username": recipient.username if recipient else None,
                "room_id": msg.room_id,
                "content": msg.content,
                "file_url": msg.file_url,
                "is_read": msg.is_read,
                "created_at": msg.created_at.isoformat(),
            }
        )

    return result
