from fastapi import FastAPI

from app.config.settings import settings
from app.core.logger import logger

from app.api.agents import router as agent_router
from app.api.tools import router as tool_router
from app.api.planner import router as planner_router
from app.api.executor import router as executor_router
from app.api.workflow import router as workflow_router
from app.api.memory import router as memory_router
from app.api.tasks import router as task_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION
)

app.include_router(agent_router)
app.include_router(tool_router)
app.include_router(planner_router)
app.include_router(executor_router)
app.include_router(workflow_router)
app.include_router(memory_router)
app.include_router(task_router)

logger.info("ACP started successfully")

@app.get("/")
def root():
    return {
        "platform": settings.APP_NAME,
        "version": settings.VERSION,
        "environment": settings.ENVIRONMENT
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
