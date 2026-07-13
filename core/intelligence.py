from agents.agent_manager import process_agents
from core.planner import planner
from core.executor import execute
from ai import ask_ai


class Intelligence:

    def process(self, user_input):

        # 1. Try direct agents first
        response = process_agents(user_input)

        if response:
            return response

        # 2. Create plan (AI reasoning)
        plan = planner(user_input)

        if plan:

            results = execute(plan)

            if results:
                return "\n".join(results)

        # 3. fallback
        return ask_ai(user_input)