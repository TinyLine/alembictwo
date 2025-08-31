from typing import Optional
from pydantic import BaseModel
from sqlmodel import SQLModel, Field

class Animal(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    age: int
    adopted: bool = Field(default=False)
    health_status: str = Field(default="Healthy")


class TaskResponse(BaseModel):
    task_id: int
    q: Optional[str] = None