from app.planner.planner import create_plan
from app.executor.executor import execute
from app.memory.memory_service import save

def run_workflow(task: str):
    plan = create_plan(task)
    result = execute(plan)

    record = {
        "task": task,
        "plan": plan,
        "execution": result
    }

    save(record)

    return record
