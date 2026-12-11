"""
Task structure

{id: int, title: str, completed: bool}

DB:
Tasks table
id: number
title: varchar
completed: boolean
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from uuid import uuid4
from fastapi.middleware.cors import CORSMiddleware
import sqlite3

app = FastAPI()

origins = [
    "http://localhost:5173/"
]

app.add_middleware(
    CORSMiddleware,
    allow_headers=["*"],
    allow_methods= ["*"],
    allow_credentials=["*"],
    allow_origins= origins,
)

DB_NAME = "todos.db"

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    completed BOOLEAN NOT NULL DEFAULT 0
    )
""")

init_db()

class CreateTask(BaseModel):
    title:str
    completed: bool = False

class UpdateTask(BaseModel):
    completed: bool

@app.get("/")
def read_root():
    return {"hello"}

@app.get("/tasks", status_code=200)
def read_tasks():
    query = "SELECT * FROM tasks;"
    with get_db() as conn:
        rows = conn.execute(query).fetchall()
        
    return [{"id": row["id"], "title": row["title"], "completed": bool(row["completed"])} 
            for row in rows]

@app.get("/tasks/{task_id}", status_code=200)
def read_task(task_id: int):
    query = f"SELECT * FROM tasks WHERE id={task_id}"
    with get_db() as conn:
        row = conn.execute(query).fetchone()
    return {"id": row["id"], "title": row["title"], "completed": bool(row["completed"])}

@app.post("/tasks", status_code=201)
def create_task(task: CreateTask):
    if not task.title.strip():
        raise HTTPException(status_code=400, detail="Title cannot be empty")
    
    query = "INSERT INTO tasks (title, completed) VALUES (?,?);"
    with get_db() as conn:
        cursor = conn.execute(query, (task.title.strip(), task.completed),)
    new_id = cursor.lastrowid
    return {"id": new_id, "title": task.title.strip(), "completed": task.completed}

@app.put("/tasks/{task_id}")
def update_task(task_id:int, task: UpdateTask):
    query = "UPDATE tasks SET completed=? WHERE id=?"
    with get_db() as conn:
        cursor = conn.execute(query, (task.completed, task_id,))
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail = "Task not found")
    return {"id": task_id, "completed": task.completed}

@app.delete("/tasks/{task_id}")
def delete_task(task_id:int):
    query = f"DELETE FROM tasks WHERE id=?"
    with get_db() as conn:
        cursor = conn.execute(query, (task_id,))
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Task not found")
    return {"message":"task deleted"}