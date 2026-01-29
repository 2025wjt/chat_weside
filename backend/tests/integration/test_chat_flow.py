import pytest
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_complete_chat_flow() -> None:
    from backend.database.models import Room, User
    from backend.database.config import SessionLocal

    db = SessionLocal()
    try:
        # 删除已存在的测试用户
        db.query(User).filter(User.username == "integration_test_user").delete()
        db.commit()

        # 从数据库获取 general 房间 ID，如果不存在则创建
        room = db.query(Room).filter(Room.name == "general").first()
        if not room:
            room = Room(name="general", is_private=False)
            db.add(room)
            db.commit()
            db.refresh(room)
        room_id = room.id
    finally:
        db.close()

    # 注册用户
    register_response = client.post(
        "/api/auth/register",
        json={"username": "integration_test_user", "password": "testpass123"},
    )
    assert register_response.status_code == 200
    token = register_response.json()["access_token"]

    # 登录用户
    login_response = client.post(
        "/api/auth/login",
        json={"username": "integration_test_user", "password": "testpass123"},
    )
    assert login_response.status_code == 200

    # 获取消息历史
    history_response = client.get(
        f"/api/messages/history?room_id={room_id}",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert history_response.status_code == 200

    print("集成测试通过")
