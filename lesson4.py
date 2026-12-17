
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Temporary in-memory database
tasks = [
    {"id": 1, "title": "Learn Python", "completed": True},
    {"id": 2, "title": "Learn FastAPI", "completed": False},
    {"id": 3, "title": "Build Task Manager", "completed": False}
]


# Request data models
class TaskCreate(BaseModel):
    title: str
    completed: bool = False


class TaskUpdate(BaseModel):
    title: str | None = None
    completed: bool | None = None


# Home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to my Task Manager API!"}


# Get all tasks
@app.get("/tasks")
def get_tasks():
    return tasks


# Get a single task by ID
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# Create a new task
@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    new_id = max((task["id"] for task in tasks), default=0) + 1

    new_task = {
        "id": new_id,
        "title": task.title,
        "completed": task.completed
    }

    tasks.append(new_task)

    return new_task


# Replace an existing task
@app.put("/tasks/{task_id}")
def replace_task(task_id: int, updated_task: TaskCreate):
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks[index] = {
                "id": task_id,
                "title": updated_task.title,
                "completed": updated_task.completed
            }
            return tasks[index]

    raise HTTPException(status_code=404, detail="Task not found")


# Partially update an existing task
@app.patch("/tasks/{task_id}")
def update_task(task_id: int, updated_data: TaskUpdate):
    for task in tasks:
        if task["id"] == task_id:
            if updated_data.title is not None:
                task["title"] = updated_data.title

            if updated_data.completed is not None:
                task["completed"] = updated_data.completed

            return task

    raise HTTPException(status_code=404, detail="Task not found")


# Delete a task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            deleted_task = tasks.pop(index)
            return {
                "message": "Task deleted successfully",
                "deleted_task": deleted_task
            }

    raise HTTPException(status_code=404, detail="Task not found")
