from app.database.database import Base, engine
from app.database.agent_model import AgentModel

Base.metadata.create_all(bind=engine)

print("ACP database initialized.")
