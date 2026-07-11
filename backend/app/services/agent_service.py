from app.models.agent import Agent
from app.services.base_service import BaseService

class AgentService(BaseService):

    def __init__(self):
        self.agents = []

    def create(self, agent: Agent):
        self.agents.append(agent)
        return agent

    def list(self):
        return self.agents

    def get(self, agent_id):
        for agent in self.agents:
            if agent.id == agent_id:
                return agent
        return None

    def delete(self, agent_id):
        self.agents = [
            a for a in self.agents
            if a.id != agent_id
        ]

agent_service = AgentService()
