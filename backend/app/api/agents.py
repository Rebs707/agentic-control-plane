from fastapi import APIRouter
from app.models.agent import Agent
from app.registry.agent_registry import register_agent, get_agents

router = APIRouter(prefix="/agents", tags=["Agents"])

@router.post("/")
def create_agent(agent: Agent):
    return register_agent(agent)

@router.get("/")
def list_agents():
    return get_agents()
