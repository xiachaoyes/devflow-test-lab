"""标签接口单元测试。"""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_task_with_tags() -> None:
    resp = client.post("/api/tasks", json={"title": "带标签任务", "tags": "后端,紧急"})
    assert resp.status_code == 201
    assert resp.json()["tags"] == "后端,紧急"


def test_filter_tasks_by_tag() -> None:
    resp = client.get("/api/tasks", params={"tag": "紧急"})
    assert resp.status_code == 200
    assert all("紧急" in item["tags"] for item in resp.json()["items"])


def test_update_tags() -> None:
    task_id = client.post("/api/tasks", json={"title": "更新标签", "tags": "前端"}).json()["id"]
    resp = client.put(f"/api/tasks/{task_id}", json={"tags": "前端,优化"})
    assert resp.status_code == 200
    assert resp.json()["tags"] == "前端,优化"
