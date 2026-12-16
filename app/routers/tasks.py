"""任务 CRUD 接口。"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Task
from app.schemas import TaskCreate, TaskListOut, TaskOut, TaskUpdate

router = APIRouter(tags=["tasks"])


def validate_pagination(page: int | None, size: int, skip: int | None, limit: int | None) -> None:
    """统一分页参数校验，错误文案面向前端用户。"""
    if page is not None and page < 1:
        raise HTTPException(status_code=422, detail="page 必须从 1 开始")
    if size < 1:
        raise HTTPException(status_code=422, detail="size 必须为正整数")
    if skip is not None and skip < 0:
        raise HTTPException(status_code=422, detail="skip 不能为负数")
    if limit is not None and limit < 1:
        raise HTTPException(status_code=422, detail="limit 必须为正整数")


# 允许的任务状态流转关系
ALLOWED_TRANSITIONS = {
    "todo": {"doing"},
    "doing": {"done", "todo"},
    "done": {"todo"},
}


@router.get("/tasks", response_model=TaskListOut)
def list_tasks(
    page: int | None = Query(default=None, ge=1),
    size: int = Query(default=20, ge=1, le=100),
    skip: int | None = Query(default=None, ge=0),
    limit: int | None = Query(default=None, ge=1, le=100),
    status: str | None = Query(default=None),
    tag: str | None = Query(default=None),
    db: Session = Depends(get_db),
) -> TaskListOut:
    """分页返回任务列表，支持按状态过滤，优先使用 page/size。"""
    validate_pagination(page, size, skip, limit)
    query = db.query(Task)
    if status:
        query = query.filter(Task.status == status)
    if tag:
        query = query.filter(Task.tags.contains(tag))
    total = query.count()
    eff_limit = limit if limit is not None else size
    if page is not None:
        offset = (page - 1) * eff_limit
    else:
        offset = skip or 0
    if offset >= total and total > 0:
        # 页码超出范围时返回最后一页，避免前端分页器出现空白页
        offset = max(total - eff_limit, 0)
    rows = query.order_by(Task.id).offset(offset).limit(eff_limit).all()
    return TaskListOut(total=total, items=[TaskOut.model_validate(r) for r in rows])


@router.post("/tasks", response_model=TaskOut, status_code=201)
def create_task(payload: TaskCreate, db: Session = Depends(get_db)) -> TaskOut:
    """创建新任务。"""
    row = Task(title=payload.title, description=payload.description, assignee=payload.assignee)
    db.add(row)
    db.commit()
    db.refresh(row)
    return TaskOut.model_validate(row)


@router.get("/tasks/{task_id}", response_model=TaskOut)
def get_task(task_id: int, db: Session = Depends(get_db)) -> TaskOut:
    """按 ID 查询任务。"""
    row = db.get(Task, task_id)
    if row is None:
        raise HTTPException(status_code=404, detail="任务不存在")
    return TaskOut.model_validate(row)


@router.put("/tasks/{task_id}", response_model=TaskOut)
def update_task(task_id: int, payload: TaskUpdate, db: Session = Depends(get_db)) -> TaskOut:
    """更新任务字段，状态流转需符合状态机约束。"""
    row = db.get(Task, task_id)
    if row is None:
        raise HTTPException(status_code=404, detail="任务不存在")
    data = payload.model_dump(exclude_unset=True)
    new_status = data.get("status")
    if new_status is not None and new_status != row.status:
        if new_status not in ALLOWED_TRANSITIONS.get(row.status, set()):
            raise HTTPException(status_code=409, detail=f"不允许的状态流转：{row.status} -> {new_status}")
    for field, value in data.items():
        setattr(row, field, value)
    db.commit()
    db.refresh(row)
    return TaskOut.model_validate(row)


@router.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int, db: Session = Depends(get_db)) -> None:
    """删除任务。"""
    row = db.get(Task, task_id)
    if row is None:
        raise HTTPException(status_code=404, detail="任务不存在")
    db.delete(row)
    db.commit()
