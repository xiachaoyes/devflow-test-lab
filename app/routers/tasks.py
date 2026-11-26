"""任务 CRUD 接口。"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Task
from app.schemas import TaskCreate, TaskListOut, TaskOut, TaskUpdate

router = APIRouter(tags=["tasks"])


@router.get("/tasks", response_model=TaskListOut)
def list_tasks(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
) -> TaskListOut:
    """分页返回任务列表。"""
    query = db.query(Task)
    total = query.count()
    rows = query.order_by(Task.id).offset(skip).limit(limit).all()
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
    """更新任务字段。"""
    row = db.get(Task, task_id)
    if row is None:
        raise HTTPException(status_code=404, detail="任务不存在")
    for field, value in payload.model_dump(exclude_unset=True).items():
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
