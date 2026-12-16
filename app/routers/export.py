"""任务列表 CSV 导出。"""
import csv
import io
from datetime import date

from fastapi import APIRouter, Depends, Query
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Task

router = APIRouter(tags=["export"])


@router.get("/tasks/export")
def export_tasks(
    status: str | None = Query(default=None),
    tag: str | None = Query(default=None),
    db: Session = Depends(get_db),
) -> StreamingResponse:
    """按当前过滤条件导出任务 CSV，带 BOM 以兼容 Excel 直接打开。"""
    query = db.query(Task)
    if status:
        query = query.filter(Task.status == status)
    if tag:
        query = query.filter(Task.tags.contains(tag))
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["id", "标题", "状态", "负责人", "标签", "创建时间", "更新时间"])
    for row in query.order_by(Task.id).all():
        writer.writerow([
            row.id,
            row.title,
            row.status,
            row.assignee or "",
            row.tags,
            row.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            row.updated_at.strftime("%Y-%m-%d %H:%M:%S"),
        ])
    filename = f"tasks_{date.today():%Y%m}.csv"
    buffer.seek(0)
    return StreamingResponse(
        iter(["\ufeff" + buffer.read()]),
        media_type="text/csv; charset=utf-8-sig",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
