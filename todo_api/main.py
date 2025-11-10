from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="To-Do List Management API")

class Task(BaseModel):
    id: int
    title: str
    description: str
    completed: bool = False

todo_list = {}

@app.post("/tasks/")
def create_task(task: Task):
    if task.id in todo_list:
        raise HTTPException(status_code=400, detail="Task ID already exists")
    todo_list[task.id] = task
    return {"message": "Task created successfully", "task": task}

@app.get("/tasks/")
def get_all_tasks():
    return {"tasks": list(todo_list.values())}

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    if task_id not in todo_list:
        raise HTTPException(status_code=404, detail="Task not found")
    return todo_list[task_id]

@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    if task_id not in todo_list:
        raise HTTPException(status_code=404, detail="Task not found")
    todo_list[task_id] = updated_task
    return {"message": "Task updated successfully", "task": updated_task}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id not in todo_list:
        raise HTTPException(status_code=404, detail="Task not found")
    del todo_list[task_id]
    return {"message": f"Task with ID {task_id} deleted successfully"}

@app.get("/")
def home():
    return {"message": "Welcome to the To-Do List Management API ✅"}
