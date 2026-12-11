"""
Task structure

{id: int, title: str, completed: bool}

DB:
Tasks table
id: number
title: varchar
completed: boolean
"""

from fastapi import FastAPI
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

@app.get("/tasks")
def read_tasks():
    # db operations to fetch tasks from db
    return {"hello"}

@app.get("/tasks/{task_id}")
def read_task(task_id):
    # db operations to fetch tasks from db
    return {"hello"}

@app.post("/tasks/{task_id}")
def create_task(task_id):
    # db operations to fetch tasks from db
    return {"hello"}

@app.put("/tasks/{task_id}")
def update_task(task_id):
    # db operations to fetch tasks from db
    return {"hello"}

@app.delete("/tasks/{task_id}")
def delete_task(task_id):
    # db operations to fetch tasks from db
    return {"hello"}