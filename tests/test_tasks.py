"""任务接口单元测试。"""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_create_and_get_task() -> None:
    resp = client.post("/api/tasks", json={"title": "编写接口文档", "assignee": "张三"})
    assert resp.status_code == 201
    task = resp.json()
    assert task["id"] > 0
    assert task["status"] == "todo"

    resp = client.get(f"/api/tasks/{task['id']}")
    assert resp.status_code == 200
    assert resp.json()["title"] == "编写接口文档"


def test_get_missing_task_returns_404() -> None:
    resp = client.get("/api/tasks/999999")
    assert resp.status_code == 404


def test_update_task_title() -> None:
    task_id = client.post("/api/tasks", json={"title": "旧标题"}).json()["id"]
    resp = client.put(f"/api/tasks/{task_id}", json={"title": "新标题"})
    assert resp.status_code == 200
    assert resp.json()["title"] == "新标题"


def test_delete_task() -> None:
    task_id = client.post("/api/tasks", json={"title": "待删除"}).json()["id"]
    resp = client.delete(f"/api/tasks/{task_id}")
    assert resp.status_code == 204
    assert client.get(f"/api/tasks/{task_id}").status_code == 404


def test_list_tasks_pagination() -> None:
    for i in range(3):
        client.post("/api/tasks", json={"title": f"分页任务{i}"})
    resp = client.get("/api/tasks", params={"skip": 0, "limit": 2})
    assert resp.status_code == 200
    body = resp.json()
    assert body["total"] >= 3
    assert len(body["items"]) == 2


def test_status_flow() -> None:
    task_id = client.post("/api/tasks", json={"title": "状态流转"}).json()["id"]
    assert client.put(f"/api/tasks/{task_id}", json={"status": "doing"}).json()["status"] == "doing"
    assert client.put(f"/api/tasks/{task_id}", json={"status": "done"}).json()["status"] == "done"


def test_invalid_transition_rejected() -> None:
    task_id = client.post("/api/tasks", json={"title": "非法流转"}).json()["id"]
    resp = client.put(f"/api/tasks/{task_id}", json={"status": "done"})
    assert resp.status_code == 409


def test_filter_by_status() -> None:
    client.post("/api/tasks", json={"title": "过滤任务"})
    resp = client.get("/api/tasks", params={"status": "todo"})
    assert resp.status_code == 200
    assert all(item["status"] == "todo" for item in resp.json()["items"])


def test_page_size_pagination() -> None:
    resp = client.get("/api/tasks", params={"page": 2, "size": 2})
    assert resp.status_code == 200
    body = resp.json()
    assert len(body["items"]) == 2


def test_done_task_reopen() -> None:
    task_id = client.post("/api/tasks", json={"title": "重开任务"}).json()["id"]
    client.put(f"/api/tasks/{task_id}", json={"status": "doing"})
    client.put(f"/api/tasks/{task_id}", json={"status": "done"})
    resp = client.put(f"/api/tasks/{task_id}", json={"status": "todo"})
    assert resp.status_code == 200
    assert resp.json()["status"] == "todo"
