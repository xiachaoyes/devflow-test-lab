"""ORM 模型定义。"""
from datetime import datetime, timezone

from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


def utcnow() -> datetime:
    """返回当前 UTC 时间。"""
    return datetime.now(timezone.utc)


class UserPref(Base):
    """用户偏好表（草案，未接入路由）。"""

    __tablename__ = "user_prefs"

    user_key: Mapped[str] = mapped_column(String(80), primary_key=True)
    prefs: Mapped[str] = mapped_column(String(500), default="{}")


class Task(Base):
    """任务表：存储待办任务及其状态。"""

    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str] = mapped_column(String(2000), default="")
    status: Mapped[str] = mapped_column(String(20), default="todo", index=True)
    assignee: Mapped[str | None] = mapped_column(String(80), default=None)
    tags: Mapped[str] = mapped_column(String(200), default="", index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)
