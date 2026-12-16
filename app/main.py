"""TaskFlow API 入口。"""
import time
import uuid

from fastapi import FastAPI, Request

from app.database import Base, engine
from app.logger import app_logger, request_id_var
from app.routers import health, tasks

app = FastAPI(title="TaskFlow API", version="0.1.0")
Base.metadata.create_all(bind=engine)
app.include_router(tasks.router, prefix="/api")
app.include_router(health.router, prefix="/api")


@app.middleware("http")
async def request_logging(request: Request, call_next):
    """记录请求日志并透传链路 ID。"""
    rid = uuid.uuid4().hex[:8]
    token = request_id_var.set(rid)
    start = time.perf_counter()
    try:
        response = await call_next(request)
    finally:
        request_id_var.reset(token)
    duration_ms = int((time.perf_counter() - start) * 1000)
    app_logger.info(
        "http_request",
        extra={"extra_fields": {
            "method": request.method,
            "path": request.url.path,
            "status": response.status_code,
            "duration_ms": duration_ms,
        }},
    )
    return response


@app.get("/health")
def health() -> dict:
    """健康检查。"""
    return {"status": "ok"}
