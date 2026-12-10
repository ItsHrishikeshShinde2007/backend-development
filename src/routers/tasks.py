import sqlite3


from fastapi import APIRouter, Depends, HTTPException
from database.connection import get_db
from src.models.task import TaskCreate, TaskUpdate, TaskPatch

router = APIRouter(
    tags=["Tasks"]
)

@router.get("/tasks")
def get_all_tasks(connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM tasks;")
    tasks = cursor.fetchall()
    return [dict(task) for task in tasks]

@router.get("/tasks/{task_id}")
def get_a_task(task_id: int, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM tasks WHERE id = ?;", (task_id,))
    task = cursor.fetchone()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found.")
    return dict(task)

@router.post("/tasks")
def add_a_new_task(task: TaskCreate, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    cursor.execute("INSERT INTO Task (title, description, priority, status, due_date, category_id) VALUES (?,?,?,?,?,?);", (task.title, task.description, task.priority, task.status, task.due_date, task.category_id))
    connection.commit()
    return {"message": "Task added successfully."}

@router.put("/tasks/{task_id}")
def update_a_task(task_id: int, task: TaskUpdate, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    if task.due_date is not None:
        due_date = task.due_date.isoformat()
    else:
        due_date = None
    cursor.execute("UPDATE Task SET title = ?, description = ?, priority = ?, status = ?, due_date = ?, category_id = ? WHERE task_id = ?;", (task.title, task.description, task.priority, task.status, task.due_date, task.category_id, task_id))
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Task not found.")
    connection.commit()
    return {"message": "Task updated successfully."}