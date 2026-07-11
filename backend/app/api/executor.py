from fastapi import APIRouter
from pydantic import BaseModel

from app.executor.executor import execute
from app.planner.planner import create_plan

router = APIRouter(prefix="/execute", tags=["Executor"])

class ExecuteRequest(BaseModel):
    task: str

@router.post("/")
def run(request: ExecuteRequest):
    plan = create_plan(request.task)
    return execute(plan)
