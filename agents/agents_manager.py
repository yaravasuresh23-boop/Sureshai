# agents/agent_manager.py

from agents.memory_agent import memory_agent
from agents.app_agent import app_agent
from agents.file_agent import file_agent


def process_agents(command):
    """
    Runs all local agents one by one.
    Returns the first response that is not None.
    """

    agents = [
        memory_agent,
        app_agent,
        file_agent,
    ]

    for agent in agents:
        result = agent(command)
        if result:
            return result

    return None