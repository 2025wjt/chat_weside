import pytest
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_complete_chat_flow() -> None:
    # 注册用户
    register_response = client.post("/api/auth/register", json={
        "username": "integration_test_user",
        "password": "testpass123"
    })
    assert register_response.status_code == 200
    token = register_response.json()["access_token"]

    # 登录用户
    login_response = client.post("/api/auth/login", json={
        "username": "integration_test_user",
        "password": "testpass123"
    })
    assert login_response.status_code == 200

    # 获取消息历史
    history_response = client.get(
        "/api/messages/history?room=general",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert history_response.status_code == 200

    print("集成测试通过")
