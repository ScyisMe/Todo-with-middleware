from fastapi import APIRouter
from typing import TYPE_CHECKING, Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends

from backend.shemas.task import TaskCreate, TaskRead, TaskUpdate
from backend.models import Task

from ..actions import crud_task
from backend.models import db_helper
from backend.config import settings


router = APIRouter(prefix=settings.prefix.todo ,tags=["ToDo"])

@router.post("/create", response_model=TaskRead)
async def create_task_view(
    task: TaskCreate,
    session: Annotated[AsyncSession, Depends(db_helper.session_dependancy)],
):
    return await crud_task.create_task(task, session)

@router.get("/get", response_model=list[TaskRead])
async def get_taks_view(
    session: Annotated[AsyncSession, Depends(db_helper.session_dependancy)],
): 
    return await crud_task.get_tasks(session)

@router.patch("/{task_id}", response_model=TaskRead)
async def update_task_view(
    task_id: str,
    update: TaskUpdate,
    session: Annotated[AsyncSession, Depends(db_helper.session_dependancy)],
): 
    return await crud_task.update_task(task_id, update, session)

@router.get("/{id}", response_model=TaskRead)
async def get_task_by_id_view(
    task_id: str,
    session: Annotated[AsyncSession, Depends(db_helper.session_dependancy)],
): 
    return await crud_task.get_task_by_id(task_id, session)

@router.delete("/{id}")
async def delete_task_view(
    task_id: str,
    session: Annotated[AsyncSession, Depends(db_helper.session_dependancy)]
):
    return await crud_task.delete_task(task_id, session)