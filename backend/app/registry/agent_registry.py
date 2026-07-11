from app.models.agent import Agent

agents = []

def register_agent(agent: Agent):
    agents.append(agent)
    return agent

def get_agents():
    return agents
