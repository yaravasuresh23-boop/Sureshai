import os
import pkgutil
import importlib

from agents.registry import get_agents
from agents.task_manager import split_tasks


# Automatically import every agent
package_path = os.path.dirname(__file__)

for _, module_name, _ in pkgutil.iter_modules([package_path]):

    if module_name in (
        "__init__",
        "planner_agent",
        "registry",
        "task_manager"
    ):
        continue

    importlib.import_module(f"agents.{module_name}")


def process_task(task):

    print("Task:", task)

    for agent in get_agents():

        print("Trying:", agent.__name__)

        try:
            result = agent(task)

            if result:
                print("Handled by:", agent.__name__)
                return result

        except Exception as e:
            print(f"{agent.__name__} error:", e)

    return None


def planner(text):

    tasks = split_tasks(text)

    responses = []

    for task in tasks:

        result = process_task(task)

        if result:
            responses.append(result)

    if responses:
        return "\n".join(responses)

    return None