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
    cursor.execute("SELECT * FROM Task;")
    tasks = cursor.fetchall()
    return [dict(task) for task in tasks]

@router.get("/tasks/{task_id}")
def get_a_task(task_id: int, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM Task WHERE task_id = ?;", (task_id,))
    task = cursor.fetchone()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found.")
    return dict(task)

@router.post("/tasks")
def add_a_new_task(task: TaskCreate, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    if task.due_date is not None:
        due_date = task.due_date.isoformat(sep=" ")
    else:
        due_date = None
    cursor.execute("INSERT INTO Task (title, description, priority, status, due_date, category_id) VALUES (?,?,?,?,?,?);", (task.title, task.description, task.priority, task.status, due_date, task.category_id))
    connection.commit()
    return {"message": "Task added successfully."}

@router.put("/tasks/{task_id}")
def update_a_task(task_id: int, task: TaskUpdate, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    if task.due_date is not None:
        due_date = task.due_date.isoformat(sep=" ")
    else:
        due_date = None
    cursor.execute("UPDATE Task SET title = ?, description = ?, priority = ?, status = ?, due_date = ?, category_id = ? WHERE task_id = ?;", (task.title, task.description, task.priority, task.status, due_date, task.category_id, task_id))
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Task not found.")
    connection.commit()
    return {"message": "Task updated successfully."}
   
@router.patch("/tasks/{task_id}")
def partially_update_task(task_id: int, task: TaskPatch, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    updates = task.model_dump(exclude_unset=True)

    if not updates:
        raise HTTPException(status_code=400, detail="No field provided for the given update")

    fields = []
    values = []

    allowed_fields = {"title","description","priority","status","due_date","category_id"}

    for key, value in updates.items():
        if key not in allowed_fields:
            raise HTTPException(status_code=400, detail=f"Invalid field: {key}")

        if key == "due_date" and value is not None:
            value = value.isoformat(sep=" ")

        if value is None and key != "due_date":
            raise HTTPException(status_code=422, detail=f"{key} cannot be set to None.")

        fields.append(f"{key} = ?")
        values.append(value)

    fields.append("updated_at = CURRENT_TIMESTAMP")
    set_clause = ", ".join(fields)
    query = f"UPDATE Task SET {set_clause} WHERE task_id = ?;"
    values.append(task_id)

    cursor.execute(query, values)

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Task not found.")

    connection.commit()
    return {"message": "Task partially updated successfully."}

@router.delete("/tasks/{task_id}")
def delete_a_task(task_id: int, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    cursor.execute("DELETE FROM Task WHERE task_id = ?;", (task_id,))
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Task does not exist.")
    connection.commit()
    return{"Message":"The task is successfully deleted."}