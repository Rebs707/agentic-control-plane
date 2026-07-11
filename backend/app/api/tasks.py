from fastapi import APIRouter
from app.models.task import Task
from app.registry.task_registry import create_task, list_tasks

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/")
def create(task: Task):
    return create_task(task)

@router.get("/")
def list_all():
    return list_tasks()
