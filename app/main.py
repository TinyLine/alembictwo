from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from app.db import get_session
from fastapi import Depends, HTTPException, FastAPI
from typing import Optional
app = FastAPI()

from app.models import Animal, TaskResponse

async def get_animal(id: int, session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Animal).where(Animal.id == id))
    animal = result.scalar_one_or_none()

    if not animal:
        raise HTTPException(status_code=404, detail="Animal not found")
    if animal.age < 0:
        raise HTTPException(status_code=400, detail="Age cannot be negative")
    
    return animal

@app.get("/tasks/{task_id}")
async def read_task(task_id: int):

    if task_id > 1000:
        print(f"Error 422: Task ID {task_id} is too large")
        raise HTTPException(status_code=422, detail="Task ID is too large. Must be <= 1000")

    task = tasks.get(task_id)  # type: ignore
    if not task:
        print(f"Error 404: Task with id {task_id} not found")
        raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")

    return task