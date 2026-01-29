import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.database.config import SessionLocal
from backend.database.models import User, Message, Room
from sqlalchemy.orm import Session

client = TestClient(app)


def setup_test_data():
    db = SessionLocal()
    try:
        db.query(Message).delete()
        db.query(Room).delete()
        db.query(User).filter(User.username.in_(["testuser1", "testuser2"])).delete()
        db.commit()

        response1 = client.post(
            "/api/auth/register",
            json={"username": "testuser1", "password": "testpassword123"},
        )
        token1 = response1.json()["access_token"]

        response2 = client.post(
            "/api/auth/register",
            json={"username": "testuser2", "password": "testpassword123"},
        )
        token2 = response2.json()["access_token"]

        user1 = db.query(User).filter(User.username == "testuser1").first()
        user2 = db.query(User).filter(User.username == "testuser2").first()

        room = Room(name="testroom", is_private=False, created_by=user1.id)
        db.add(room)
        db.commit()
        db.refresh(room)

        msg1 = Message(
            sender_id=user1.id,
            recipient_id=user2.id,
            room_id=room.id,
            content="Hello from user1",
        )
        msg2 = Message(
            sender_id=user2.id,
            recipient_id=user1.id,
            room_id=room.id,
            content="Reply from user2",
        )
        msg3 = Message(
            sender_id=user1.id,
            room_id=room.id,
            content="Room message",
        )
        db.add_all([msg1, msg2, msg3])
        db.commit()

        return user1.id, user2.id, room.id, token1, token2
    finally:
        db.close()


def test_get_room_messages():
    user1_id, user2_id, room_id, token1, token2 = setup_test_data()
    token = token1

    response = client.get(
        f"/api/messages/history?room_id={room_id}",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 3
    assert data[0]["room_id"] == room_id
    assert "sender_username" in data[0]
    assert "content" in data[0]


def test_get_direct_messages():
    user1_id, user2_id, room_id, token1, token2 = setup_test_data()
    token = token1

    response = client.get(
        f"/api/messages/direct?recipient_id={user2_id}",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert all(msg["recipient_id"] in [user1_id, user2_id] for msg in data)
    assert all(msg["sender_id"] in [user1_id, user2_id] for msg in data)


def test_get_unread_messages():
    user1_id, user2_id, room_id, token1, token2 = setup_test_data()
    token = token2

    response = client.get(
        "/api/messages/unread",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["recipient_id"] == user2_id
    assert data[0]["is_read"] == False


def test_get_room_messages_with_limit():
    user1_id, user2_id, room_id, token1, token2 = setup_test_data()
    token = token1

    response = client.get(
        f"/api/messages/history?room_id={room_id}&limit=2",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


def test_get_room_messages_unauthorized():
    user1_id, user2_id, room_id, token1, token2 = setup_test_data()

    response = client.get(f"/api/messages/history?room_id={room_id}")

    assert response.status_code in [401, 403]


def test_get_room_messages_invalid_token():
    user1_id, user2_id, room_id, token1, token2 = setup_test_data()

    response = client.get(
        f"/api/messages/history?room_id={room_id}",
        headers={"Authorization": "Bearer invalid_token"},
    )

    assert response.status_code == 401
