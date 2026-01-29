import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.database.config import SessionLocal
from backend.database.models import User
from sqlalchemy.orm import Session

client = TestClient(app)


def test_register_user():
    db = SessionLocal()
    try:
        db.query(User).filter(User.username == "testuser").delete()
        db.commit()
    finally:
        db.close()

    response = client.post(
        "/api/auth/register",
        json={"username": "testuser", "password": "testpassword123"},
    )

    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "username" in data
    assert data["username"] == "testuser"
    assert data["token_type"] == "bearer"


def test_register_duplicate_user():
    response = client.post(
        "/api/auth/register",
        json={"username": "testuser", "password": "testpassword123"},
    )
    assert response.status_code == 400


def test_register_short_password():
    response = client.post(
        "/api/auth/register", json={"username": "newuser", "password": "123"}
    )
    assert response.status_code == 422


def test_login_user():
    response = client.post(
        "/api/auth/login", json={"username": "testuser", "password": "testpassword123"}
    )

    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["username"] == "testuser"
    assert data["token_type"] == "bearer"


def test_login_invalid_credentials():
    response = client.post(
        "/api/auth/login", json={"username": "wronguser", "password": "wrongpassword"}
    )
    assert response.status_code == 401
