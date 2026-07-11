from pydantic import BaseModel

class Task(BaseModel):
    id: str
    name: str
    status: str = "PENDING"
