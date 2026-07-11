from fastapi import APIRouter
from app.memory.memory_service import get_all

router = APIRouter(prefix="/memory", tags=["Memory"])

@router.get("/")
def list_memory():
    return get_all()
