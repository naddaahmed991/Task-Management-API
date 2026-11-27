
from fastapi import FastAPI, HTTPException
from dataclasses import asdict

from models import Task
from schemas import TaskCreate, TaskUpdate, TaskResponse


app = FastAPI(title="Task Management API")

tasks: dict[int, Task] = {}


@app.post("/tasks", response_model=TaskResponse)
def create_task(task_data: TaskCreate):

    data = task_data.model_dump()

    task_id = max(tasks.keys(), default=0) + 1

    new_task = Task(
        task_id=task_id,
        **data
    )

    tasks[task_id] = new_task

    response_data = asdict(new_task)

    return TaskResponse(**response_data)


@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks():

    result = []

    for task in tasks.values():
        task_dict = asdict(task)
        task_response = TaskResponse(**task_dict)
        result.append(task_response)

    return result


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    del tasks[task_id]

    return {"message": "Task deleted successfully"}


@app.patch("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, update_data: TaskUpdate):

    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    updates = update_data.model_dump(exclude_unset=True)

    existing_task = tasks[task_id]

    existing_data = asdict(existing_task)

    merged_data = {**existing_data, **updates}

    updated_task = Task(**merged_data)

    tasks[task_id] = updated_task

    response_data = asdict(updated_task)

    return TaskResponse(**response_data)
