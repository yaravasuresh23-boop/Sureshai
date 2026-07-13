# agents/registry.py

AGENTS = []


def register(agent):
    """Register an agent."""
    AGENTS.append(agent)


def register_agent(agent):
    """Alias for register()."""
    register(agent)


def get_agents():
    return AGENTS