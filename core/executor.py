from agents.user_profile_agent import process as user_profile_process
from agents.app_agent import process as app_process
from agents.browser_agent import process as browser_process
from agents.file_agent import process as file_process

AGENT_MAP = {
    "user_profile_agent": user_profile_process,
    "app_agent": app_process,
    "browser_agent": browser_process,
    "file_agent": file_process,
}


def execute(plan):

    if not plan:
        return None

    for step in plan:

        agent = step.get("agent")
        task = step.get("task")
        parameters = step.get("parameters", {})

        if agent not in AGENT_MAP:
            print(f"Unknown agent: {agent}")
            continue

        try:
            result = AGENT_MAP[agent](task, parameters)

            if result:
                return result

        except Exception as e:
            return f"Executor Error: {e}"

    return None