from fastapi import APIRouter
from pydantic import BaseModel
from app.workflow.workflow import run_workflow

router = APIRouter(prefix="/workflow", tags=["Workflow"])

class WorkflowRequest(BaseModel):
    task: str

@router.post("/")
def execute_workflow(request: WorkflowRequest):
    return run_workflow(request.task)
