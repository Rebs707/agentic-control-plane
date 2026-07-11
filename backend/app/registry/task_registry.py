from app.models.task import Task

tasks = []

def create_task(task: Task):
    tasks.append(task)
    return task

def list_tasks():
    return tasks
