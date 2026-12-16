"""状态流转边界用例。"""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_full_lifecycle() -> None:
    task_id = client.post("/api/tasks", json={"title": "完整生命周期"}).json()["id"]
    assert client.put(f"/api/tasks/{task_id}", json={"status": "doing"}).status_code == 200
    assert client.put(f"/api/tasks/{task_id}", json={"status": "done"}).status_code == 200
    assert client.put(f"/api/tasks/{task_id}", json={"status": "todo"}).status_code == 200


def test_doing_back_to_todo_allowed() -> None:
    task_id = client.post("/api/tasks", json={"title": "回退用例"}).json()["id"]
    client.put(f"/api/tasks/{task_id}", json={"status": "doing"})
    assert client.put(f"/api/tasks/{task_id}", json={"status": "todo"}).status_code == 200


def test_unknown_status_rejected() -> None:
    task_id = client.post("/api/tasks", json={"title": "未知状态"}).json()["id"]
    resp = client.put(f"/api/tasks/{task_id}", json={"status": "archived"})
    assert resp.status_code == 409
