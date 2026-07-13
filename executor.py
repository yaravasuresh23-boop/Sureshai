from agents.app_agent import app_agent
from agents.browser_agent import browser_agent
from agents.file_agent import file_agent
from agents.coding_agent import coding_agent
from agents.memory_agent import memory_agent


AGENT_MAP = {
    "app_agent": app_agent,
    "browser_agent": browser_agent,
    "file_agent": file_agent,
    "coding_agent": coding_agent,
    "memory_agent": memory_agent,
}


def execute(plan):
    """
    Executes the plan returned by the planner.
    """

    results = []

    if not isinstance(plan, list):
        return "Invalid plan."

    for step in plan:

        # If planner already returned a response, return it directly
        if "response" in step:
            results.append(step["response"])
            continue

        agent_name = step.get("agent")
        task = step.get("task")

        if not agent_name:
            results.append("Planner did not specify an agent.")
            continue

        agent = AGENT_MAP.get(agent_name)

        if not agent:
            results.append(f"Unknown agent: {agent_name}")
            continue

        try:
            result = agent(task)

            if result:
                results.append(result)

        except Exception as e:
            results.append(f"Error in {agent_name}: {e}")

    return "\n".join(results)