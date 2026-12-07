from pydantic import BaseModel
from datetime import datetime
from typing import Literal


class TaskCreate(BaseModel):
    title: str
    description: str
    priority : Literal['Low', 'Medium', 'High']
    status : Literal['Pending', 'In Progress', 'Completed']
    due_date : datetime | None = None
    category_id : int

class TaskUpdate(BaseModel):
    title: str
    description: str
    priority : Literal['Low', 'Medium', 'High']
    status : Literal['Pending', 'In Progress', 'Completed']
    due_date : datetime | None = None
    category_id : int

class TaskPatch(BaseModel):
    title: str | None = None
    description: str | None = None
    priority : Literal['Low', 'Medium', 'High'] | None = None
    status : Literal['Pending', 'In Progress', 'Completed'] | None = None
    due_date : datetime | None = None
    category_id : int | None = None