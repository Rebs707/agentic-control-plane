from fastapi import APIRouter
from app.models.tool import Tool
from app.registry.tool_registry import register_tool, get_tools

router = APIRouter(prefix="/tools", tags=["Tools"])

@router.post("/")
def create_tool(tool: Tool):
    return register_tool(tool)

@router.get("/")
def list_tools():
    return get_tools()
