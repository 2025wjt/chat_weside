import pytest
from backend.websocket_manager import ConnectionManager


def test_websocket_manager():
    manager = ConnectionManager()

    import asyncio

    asyncio.run(manager.connect("user1", "room1", "ws1"))
    assert len(manager.active_connections["room1"]) == 1
    assert manager.active_connections["room1"][0]["user_id"] == "user1"

    asyncio.run(manager.connect("user2", "room1", "ws2"))
    assert len(manager.active_connections["room1"]) == 2

    asyncio.run(manager.disconnect("room1", "ws1"))
    assert len(manager.active_connections["room1"]) == 1

    asyncio.run(manager.disconnect("room1", "ws2"))
    assert len(manager.active_connections["room1"]) == 0
