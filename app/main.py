"""TaskFlow API 入口。"""
from fastapi import FastAPI

app = FastAPI(title="TaskFlow API", version="0.1.0")


@app.get("/health")
def health() -> dict:
    """健康检查。"""
    return {"status": "ok"}
