"""健康检查与运行状态接口。"""
from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import get_db

router = APIRouter(tags=["health"])


@router.get("/health/detail")
def health_detail(db: Session = Depends(get_db)) -> dict:
    """返回应用与数据库连通状态，供负载均衡探活使用。"""
    db_status = "ok"
    try:
        db.execute(text("SELECT 1"))
    except Exception:
        db_status = "down"
    return {"status": "ok" if db_status == "ok" else "degraded", "database": db_status}
