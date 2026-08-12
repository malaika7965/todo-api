from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
 
app = FastAPI(
    title="Task API",
    description="A simple API to manage a to-do list",
    version="1.0"
)
 
class NewTask(BaseModel):
    title: str
 
class UpdateTask(BaseModel):
    title: str
    done: bool
 
tasks = [
    {"id": 1, "title": "Buy milk and eggs", "done": True},
    {"id": 3, "title": "Call mom", "done": True},
    {"id": 4, "title": "Buy groceries", "done": False}
]
 
@app.get("/", summary="Root endpoint - shows API info")
def hello():
    return {"message": "Hello, this is my Task API!"}
 
@app.get("/health", summary="Check if server is alive")
def health():
    return {"status": "ok"}
 
@app.get("/tasks", summary="Get all tasks")
def get_all_tasks():
    return tasks
 
@app.get("/tasks/{task_id}", summary="Get a single task by ID")
def get_one_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")
 
@app.post("/tasks", status_code=201, summary="Create a new task")
def create_task(new_task: NewTask):
    if not new_task.title.strip():
        raise HTTPException(status_code=400, detail="Title cannot be empty")
 
    next_id = max(task["id"] for task in tasks) + 1
    task = {"id": next_id, "title": new_task.title, "done": False}
    tasks.append(task)
    return task
 
@app.put("/tasks/{task_id}", summary="Update an existing task")
def update_task(task_id: int, updated: UpdateTask):
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = updated.title
            task["done"] = updated.done
            return task
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")
 
@app.delete("/tasks/{task_id}", status_code=204, summary="Delete a task")
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")
 