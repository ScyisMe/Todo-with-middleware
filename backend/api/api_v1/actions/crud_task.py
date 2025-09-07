from backend.models.task import Task
from backend.shemas.task import TaskCreate, TaskUpdate
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status
from datetime import datetime

async def create_task(
    task: TaskCreate,
    session: AsyncSession,
) -> Task:
    task = Task(**task.model_dump())
    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task

async def get_tasks(session: AsyncSession) -> list[Task]:
    result = await session.execute(select(Task))
    return result.scalars().all()

async def update_task(
    task_id: str,
    update: TaskUpdate, session: AsyncSession,
):
    stmt = select(Task).where(Task.id == task_id)
    result = await session.execute(stmt)
    task = result.scalar_one_or_none()
    
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task wasn't found!")
    
    update_task = update.model_dump(exclude_unset=True)
    for key, val in update_task.items():
        setattr(task, key, val)
        
    task.updated_at = datetime.now()
    
    await session.commit()
    await session.refresh(task)
    return task

async def get_task_by_id(
    task_id: str,
    session: AsyncSession
):
    stmt = select(Task).where(Task.id == task_id)
    result = await session.execute(stmt)
    task = result.scalar_one_or_none()
    
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task wasn't found!")
    return task

async def delete_task(
    task_id: str,
    session: AsyncSession,
) -> bool:
    stmt = select(Task).where(Task.id == task_id)
    result = await session.execute(stmt)
    task = result.scalar_one_or_none() 
    
    if not task:
        return False
        
    await session.delete(task)
    await session.commit()
    await session.refresh(task)
    return True