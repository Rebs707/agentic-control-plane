from fastapi import APIRouter
from pydantic import BaseModel
from app.planner.planner import create_plan

router = APIRouter(prefix="/planner", tags=["Planner"])

class TaskRequest(BaseModel):
    task: str

@router.post("/")
def plan(request: TaskRequest):
    return create_plan(request.task)
