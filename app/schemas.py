"""Pydantic 请求/响应模型。"""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class TaskCreate(BaseModel):
    """创建任务的入参。"""

    title: str = Field(min_length=1, max_length=200)
    description: str = Field(default="", max_length=2000)
    assignee: str | None = Field(default=None, max_length=80)
    tags: str = Field(default="", max_length=200)

    @field_validator("title")
    @classmethod
    def title_not_blank(cls, value: str) -> str:
        """拒绝纯空白标题，并去除首尾空白。"""
        value = value.strip()
        if not value:
            raise ValueError("任务标题不能为空白")
        return value


class TaskUpdate(BaseModel):
    """更新任务的入参，所有字段均可选。"""

    title: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=2000)
    status: str | None = Field(default=None, max_length=20)
    assignee: str | None = Field(default=None, max_length=80)
    tags: str | None = Field(default=None, max_length=200)


class TaskOut(BaseModel):
    """任务详情响应。"""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    status: str
    assignee: str | None
    tags: str = ""
    created_at: datetime
    updated_at: datetime


class TaskListOut(BaseModel):
    """任务列表分页响应。"""

    total: int
    items: list[TaskOut]
