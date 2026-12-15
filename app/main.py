"""TaskFlow API 入口。"""
from fastapi import FastAPI

from app.database import Base, engine
from app.routers import export, tasks

app = FastAPI(title="TaskFlow API", version="0.1.0")
Base.metadata.create_all(bind=engine)
app.include_router(tasks.router, prefix="/api")
app.include_router(export.router, prefix="/api")


@app.get("/health")
def health() -> dict:
    """健康检查。"""
    return {"status": "ok"}
