from pydantic import BaseModel

class Tool(BaseModel):
    id: str
    name: str
    description: str
    status: str = "ACTIVE"
