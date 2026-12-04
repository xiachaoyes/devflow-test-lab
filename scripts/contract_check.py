"""接口契约校验：确保 /api/tasks 响应字段与前端依赖的契约一致。

前端列表页直接消费任务字段集合，任何字段增删都必须同步契约文件并评审，
避免线上前端出现渲染异常。
"""
from fastapi.testclient import TestClient

EXPECTED_TASK_KEYS = {"id", "title", "description", "status", "assignee", "created_at", "updated_at"}


def main() -> None:
    from app.main import app

    client = TestClient(app)
    resp = client.get("/api/tasks")
    resp.raise_for_status()
    payload = resp.json()
    assert "total" in payload, "响应缺少 total 字段"
    for item in payload["items"]:
        keys = set(item.keys())
        if keys != EXPECTED_TASK_KEYS:
            diff = keys.symmetric_difference(EXPECTED_TASK_KEYS)
            raise AssertionError(f"接口契约校验失败：任务字段集合发生变化，差异字段 {diff}，请同步前端契约")
    print("contract check passed")


if __name__ == "__main__":
    main()
