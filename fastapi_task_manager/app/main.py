from typing import Optional

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="...",
    description="...",
    version="1.0.0",
)


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    completed: bool = False


class Task(TaskCreate):
    id: int


tasks: list[Task] = [
    Task(
        id=1,
        title="Découvrir FastAPI",
        description="Créer et tester une API REST",
        completed=False,
    )
]


@app.get("/", tags=["Accueil"])
def home():
    return {"message": "Bienvenue sur Task Manager API"}


@app.get("/student", tags=["Étudiant"])
def student_information():
    return {
        "name": "CELYS Gerald",
        "student_code": "XXXXYYYY",
    }


@app.get("/tasks", response_model=list[Task], tags=["Tasks"])
def list_tasks():
    return tasks

def find_task(task_id: int) -> Optional[Task]:
    for task in tasks:
        if task.id == task_id:
            return task
    return None


@app.get("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
def get_task(task_id: int):
    task = find_task(task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tâche introuvable",
        )
    return task


@app.post(
    "/tasks",
    response_model=Task,
    status_code=status.HTTP_201_CREATED,
    tags=["Tasks"],
)
def create_task(task_data: TaskCreate):
    new_id = max((task.id for task in tasks), default=0) + 1
    new_task = Task(id=new_id, **task_data.model_dump())
    tasks.append(new_task)
    return new_task