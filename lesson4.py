from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class TaskCreate(BaseModel):
    title: str
    completed: bool = False

tasks = [
    {
        "id": 1,
        "title": "Learn Python",
        "completed": True
    },
    {
        "id": 2,
        "title": "Learn FastAPI",
        "completed": False
    },
    {
        "id": 3,
        "title": "Build Task Manager",
        "completed": False
    },
    {
        "id":4,
        "title": "Learn german",
        "completed": "false"
    }
]


@app.get("/")
def home():
    return {"message": "Welcome to my Task Manager API!"}


@app.get("/tasks")
def get_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
   for task in tasks:
       if task ["id"] == task_id:  # Find the task with the matching ID
            return task # Return it
   return {"error": "Task not found"}

@app.post("/tasks")
def create_task(task: TaskCreate):
    new_task = {
        "id": len(tasks) + 1,
        "title": task.title,
        "completed": task.completed
    }

    tasks.append(new_task)

    return new_task
