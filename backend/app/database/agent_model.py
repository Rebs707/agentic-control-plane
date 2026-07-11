from sqlalchemy import Column, String
from app.database.database import Base

class AgentModel(Base):
    __tablename__ = "agents"

    id = Column(String, primary_key=True, index=True)
    name = Column(String)
    description = Column(String)
    status = Column(String)
