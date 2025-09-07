from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional


class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None


class TaskRead(TaskBase):
    id: UUID
    is_completed: bool
    created_at: datetime
    updated_at: Optional[datetime] = None