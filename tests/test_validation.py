"""入参校验单元测试。"""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_size_zero_rejected() -> None:
    resp = client.get("/api/tasks", params={"size": 0})
    assert resp.status_code == 422


def test_page_zero_rejected() -> None:
    resp = client.get("/api/tasks", params={"page": 0})
    assert resp.status_code == 422


def test_limit_zero_rejected() -> None:
    resp = client.get("/api/tasks", params={"skip": 0, "limit": 0})
    assert resp.status_code == 422


def test_blank_title_rejected() -> None:
    resp = client.post("/api/tasks", json={"title": "   "})
    assert resp.status_code == 422


def test_title_stripped() -> None:
    resp = client.post("/api/tasks", json={"title": "  前后空白  "})
    assert resp.status_code == 201
    assert resp.json()["title"] == "前后空白"
