from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3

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

# Database se connection banate hain
def get_connection():
    conn = sqlite3.connect("tasks.db")
    conn.row_factory = sqlite3.Row  # taake results dictionary jaisi dikhein
    return conn

# Server start hote hi ye function chalega
def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Table banao agar exist nahi karti
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            done BOOLEAN NOT NULL
        )
    """)

    # Check karo table khaali hai ya nahi
    cursor.execute("SELECT COUNT(*) FROM tasks")
    count = cursor.fetchone()[0]

    # Sirf tab example tasks daalo jab table khaali ho
    if count == 0:
        cursor.execute("INSERT INTO tasks (title, done) VALUES (?, ?)", ("Buy milk", False))
        cursor.execute("INSERT INTO tasks (title, done) VALUES (?, ?)", ("Finish assignment", False))
        cursor.execute("INSERT INTO tasks (title, done) VALUES (?, ?)", ("Call mom", True))

    conn.commit()
    conn.close()

# App start hote hi database ready karo
init_db()


@app.get("/", summary="Root endpoint - shows API info")
def hello():
    return {"message": "Hello, this is my Task API!"}


@app.get("/health", summary="Check if server is alive")
def health():
    return {"status": "ok"}


@app.get("/tasks", summary="Get all tasks")
def get_all_tasks():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
    conn.close()

    tasks = [dict(row) for row in rows]
    return tasks


@app.get("/tasks/{task_id}", summary="Get a single task by ID")
def get_one_task(task_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    row = cursor.fetchone()
    conn.close()

    if row is None:
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found")

    return dict(row)


@app.post("/tasks", status_code=201, summary="Create a new task")
def create_task(new_task: NewTask):
    if not new_task.title.strip():
        raise HTTPException(status_code=400, detail="Title cannot be empty")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tasks (title, done) VALUES (?, ?)",
        (new_task.title, False)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return {"id": new_id, "title": new_task.title, "done": False}


@app.put("/tasks/{task_id}", summary="Update an existing task")
def update_task(task_id: int, updated: UpdateTask):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    row = cursor.fetchone()

    if row is None:
        conn.close()
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found")

    cursor.execute(
        "UPDATE tasks SET title = ?, done = ? WHERE id = ?",
        (updated.title, updated.done, task_id)
    )
    conn.commit()
    conn.close()

    return {"id": task_id, "title": updated.title, "done": updated.done}


@app.delete("/tasks/{task_id}", status_code=204, summary="Delete a task")
def delete_task(task_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    row = cursor.fetchone()

    if row is None:
        conn.close()
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found")

    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return