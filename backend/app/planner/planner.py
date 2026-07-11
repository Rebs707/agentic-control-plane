from app.models.agent import Agent

def create_plan(task: str):
    return {
        "task": task,
        "steps": [
            "Analyze task",
            "Select agent",
            "Execute tool",
            "Return result"
        ]
    }
